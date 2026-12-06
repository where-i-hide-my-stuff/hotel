import { Route, Routes } from 'react-router-dom'
import { Layout } from './components/Layout'
import { DesignSystem } from './pages/DesignSystem'
import { Home, NotFound } from './pages/Simple'

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="design-system" element={<DesignSystem />} />
        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  )
}
