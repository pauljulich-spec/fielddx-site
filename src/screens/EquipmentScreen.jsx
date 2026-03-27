import { useParams, useNavigate } from 'react-router-dom'
import { useEquipmentData } from '../hooks/useFieldDXData'
import EquipmentTypeTile from '../components/EquipmentTypeTile'
import BackButton from '../components/BackButton'

const EQUIPMENT_ICONS = {
  gas_furnace: '\uD83D\uDD25',
  heat_pump: '\u2744\uFE0F',
  air_handler: '\uD83C\uDF2C\uFE0F',
  boiler: '\u2668\uFE0F',
  mini_split: '\uD83C\uDF21\uFE0F',
  water_heater: '\uD83D\uDCA7',
  package_unit: '\uD83D\uDCE6',
}

export default function EquipmentScreen() {
  const { manufacturerSlug } = useParams()
  const navigate = useNavigate()
  const { data: mfr, loading } = useEquipmentData(manufacturerSlug)

  if (loading) return null
  if (!mfr) return <div className="p-4 text-red-400">Manufacturer not found.</div>

  const equipmentTypes = mfr.equipment_types || []

  return (
    <div className="min-h-screen bg-slate-900 pb-8">
      <header className="bg-slate-800 border-b border-slate-700 px-4 py-4">
        <BackButton onClick={() => navigate('/')} />
        <h1 className="text-xl font-bold text-white mt-2">{mfr.name || mfr.manufacturer}</h1>
        <p className="text-sm text-slate-400 mt-0.5">Select equipment type</p>
      </header>

      <main className="px-3 pt-4">
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
          {equipmentTypes.map(et => (
            <EquipmentTypeTile
              key={et.type}
              equipmentType={et}
              icon={EQUIPMENT_ICONS[et.type] || '\uD83D\uDD27'}
              manufacturerSlug={manufacturerSlug}
            />
          ))}
        </div>
        {equipmentTypes.length === 0 && (
          <p className="text-slate-500 text-center mt-8">No equipment data available yet.</p>
        )}
      </main>
    </div>
  )
}
