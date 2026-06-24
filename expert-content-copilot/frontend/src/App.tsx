import { Routes, Route } from 'react-router-dom';
import { Box } from '@mui/material';
import Sidebar from './components/common/Sidebar';
import Dashboard from './pages/Dashboard';
import PostsPage from './pages/PostsPage';
import IdeasPage from './pages/IdeasPage';
import TopicGraph from './pages/TopicGraph';
import AnalyticsPage from './pages/AnalyticsPage';

function App() {
  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      <Sidebar />
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          ml: '240px',
          p: 3,
          backgroundColor: '#f5f7fa',
          minHeight: '100vh',
        }}
      >
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/posts" element={<PostsPage />} />
          <Route path="/ideas" element={<IdeasPage />} />
          <Route path="/graph" element={<TopicGraph />} />
          <Route path="/analytics" element={<AnalyticsPage />} />
        </Routes>
      </Box>
    </Box>
  );
}

export default App;
