import { useManufacturers } from '../hooks/useFieldDXData'
import ManufacturerTile from '../components/ManufacturerTile'

const HEADER_HEIGHT = 'pt-safe-top'

export default function HomeScreen() {
  const { data, loading } = useManufacturers()

  if (loading) return null

  const manufacturers = data?.manufacturers || []

  return (
    <div className="min-h-screen bg-slate-900 pb-8">
      <header className="bg-slate-800 border-b border-slate-700 px-4 py-4">
        <h1 className="text-xl font-bold text-white tracking-tight">FieldDX</h1>
        <p className="text-sm text-slate-400 mt-0.5">Error Code Reference</p>
      </header>

      <main className="px-3 pt-4">
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
          {manufacturers.map(mfr => (
            <ManufacturerTile key={mfr.slug} manufacturer={mfr} />
          ))}
        </div>
      </main>
    </div>
  )
}
