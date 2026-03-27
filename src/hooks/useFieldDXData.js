import { useState, useEffect } from 'react'

const cache = {}

export function useManufacturers() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (cache['manufacturers']) {
      setData(cache['manufacturers'])
      setLoading(false)
      return
    }
    fetch('/data/manufacturers.json')
      .then(r => r.json())
      .then(d => {
        cache['manufacturers'] = d
        setData(d)
        setLoading(false)
      })
      .catch(() => setLoading(false))
  }, [])

  return { data, loading }
}

export function useEquipmentData(manufacturerSlug, equipmentType) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (!manufacturerSlug) return

    // If equipmentType is provided, fetch that specific file
    // Otherwise, we need the manufacturer index to know what equipment types exist
    const key = equipmentType
      ? `${manufacturerSlug}/${equipmentType}`
      : `${manufacturerSlug}/index`

    if (cache[key]) {
      setData(cache[key])
      setLoading(false)
      return
    }

    if (equipmentType) {
      fetch(`/data/${manufacturerSlug}/${equipmentType}.json`)
        .then(r => r.json())
        .then(d => {
          cache[key] = d
          setData(d)
          setLoading(false)
        })
        .catch(() => setLoading(false))
    } else {
      // Load manufacturer index from manufacturers.json
      const mfrPromise = cache['manufacturers']
        ? Promise.resolve(cache['manufacturers'])
        : fetch('/data/manufacturers.json').then(r => r.json())

      mfrPromise.then(mfrs => {
        cache['manufacturers'] = mfrs
        const mfr = mfrs.manufacturers.find(m => m.slug === manufacturerSlug)
        if (mfr) {
          cache[key] = mfr
          setData(mfr)
        }
        setLoading(false)
      }).catch(() => setLoading(false))
    }
  }, [manufacturerSlug, equipmentType])

  return { data, loading }
}

export function useCodeDetail(manufacturerSlug, equipmentType, seriesId, codeId) {
  const { data: eqData, loading } = useEquipmentData(manufacturerSlug, equipmentType)
  const [result, setResult] = useState(null)

  useEffect(() => {
    if (!eqData || !seriesId || !codeId) return

    const etList = eqData.equipment_types || []
    for (const et of etList) {
      for (const series of et.series || []) {
        if (series.series_id === seriesId) {
          const code = series.error_codes.find(c => c.code_id === codeId)
          if (code) {
            setResult({ series, code })
            return
          }
        }
      }
    }
  }, [eqData, seriesId, codeId])

  return { data: result, loading }
}
