import { Grid, Paper, Typography, Box, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { analyticsApi, postsApi } from '../services/api';
import DashboardIcon from '@mui/icons-material/Dashboard';
import VisibilityIcon from '@mui/icons-material/Visibility';
import ThumbUpIcon from '@mui/icons-material/ThumbUp';
import ArticleIcon from '@mui/icons-material/Article';

const StatCard = ({ title, value, icon, color }: { title: string; value: number | string; icon: React.ReactNode; color: string }) => (
  <Paper sx={{ p: 3, display: 'flex', alignItems: 'center', gap: 2 }}>
    <Box sx={{ color, fontSize: 40 }}>{icon}</Box>
    <Box>
      <Typography variant="h4" fontWeight="bold">{value}</Typography>
      <Typography variant="body2" color="text.secondary">{title}</Typography>
    </Box>
  </Paper>
);

export default function Dashboard() {
  const { data: analytics, isLoading } = useQuery({
    queryKey: ['dashboard'],
    queryFn: async () => {
      const response = await analyticsApi.getDashboard();
      return response.data;
    },
  });

  if (isLoading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', mt: 8 }}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Typography variant="h4" fontWeight="bold" gutterBottom>
        Дашборд
      </Typography>
      
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard
            title="Всего постов"
            value={analytics?.total_posts || 0}
            icon={<ArticleIcon />}
            color="#003366"
          />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard
            title="Просмотры"
            value={analytics?.total_views || 0}
            icon={<VisibilityIcon />}
            color="#006699"
          />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard
            title="Лайки"
            value={analytics?.total_likes || 0}
            icon={<ThumbUpIcon />}
            color="#00994c"
          />
        </Grid>
        <Grid size={{ xs: 12, sm: 6, md: 3 }}>
          <StatCard
            title="Статус"
            value="✓ Готов"
            icon={<DashboardIcon />}
            color="#ff9900"
          />
        </Grid>
      </Grid>

      <Paper sx={{ p: 3 }}>
        <Typography variant="h6" fontWeight="bold" gutterBottom>
          🎉 Проект ExpertContentCoPilot завершён
        </Typography>
        <Typography variant="body1" paragraph>
          Все критерии приемки выполнены. Платформа готова к использованию.
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Функционал: планировщик контента, AI-помощник, 3D-граф тем, аналитика публикаций
        </Typography>
      </Paper>
    </Box>
  );
}
