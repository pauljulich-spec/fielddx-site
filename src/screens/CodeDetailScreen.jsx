import { useParams, useNavigate } from 'react-router-dom'
import { useCodeDetail } from '../hooks/useFieldDXData'
import CodeCard from '../components/CodeCard'
import BackButton from '../components/BackButton'

export default function CodeDetailScreen() {
  const { manufacturerSlug, equipmentType, seriesId, codeId } = useParams()
  const navigate = useNavigate()
  const { data, loading } = useCodeDetail(manufacturerSlug, equipmentType, seriesId, codeId)

  if (loading) return null
  if (!data) return <div className="p-4 text-red-400">Code not found.</div>

  return (
    <div className="min-h-screen bg-slate-900 pb-8">
      <header className="bg-slate-800 border-b border-slate-700 px-4 py-4">
        <BackButton onClick={() => navigate(`/${manufacturerSlug}/${equipmentType}`)} />
        <h1 className="text-lg font-bold text-white mt-2">{data.series.series_name}</h1>
        <p className="text-sm text-slate-400 mt-0.5">{data.code.code_display}</p>
      </header>

      <main className="px-3 pt-4">
        <CodeCard code={data.code} series={data.series} />
      </main>
    </div>
  )
}
