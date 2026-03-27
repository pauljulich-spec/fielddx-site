import { Routes, Route } from 'react-router-dom'
import HomeScreen from './screens/HomeScreen'
import EquipmentScreen from './screens/EquipmentScreen'
import SeriesScreen from './screens/SeriesScreen'
import CodeDetailScreen from './screens/CodeDetailScreen'

export default function App() {
  return (
    <div className="min-h-screen bg-slate-900">
      <Routes>
        <Route path="/" element={<HomeScreen />} />
        <Route path="/:manufacturerSlug" element={<EquipmentScreen />} />
        <Route path="/:manufacturerSlug/:equipmentType" element={<SeriesScreen />} />
        <Route path="/:manufacturerSlug/:equipmentType/:seriesId/:codeId" element={<CodeDetailScreen />} />
      </Routes>
    </div>
  )
}
