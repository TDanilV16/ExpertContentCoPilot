import { useState } from 'react';
import {
  Box,
  Typography,
  Paper,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Grid,
  Chip,
  Card,
  CardContent,
  IconButton,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { postsApi, analyticsApi } from '../services/api';
import AddIcon from '@mui/icons-material/Add';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import PublishIcon from '@mui/icons-material/Publish';
import AutoFixHighIcon from '@mui/icons-material/AutoFixHigh';

export default function PostsPage() {
  const [open, setOpen] = useState(false);
  const [editingPost, setEditingPost] = useState<any>(null);
  const [formData, setFormData] = useState({ title: '', content: '', platform: 'telegram', scheduled_at: '' });
  const [analysis, setAnalysis] = useState<any>(null);
  const queryClient = useQueryClient();

  const { data: posts } = useQuery({
    queryKey: ['posts'],
    queryFn: async () => {
      const response = await postsApi.getAll();
      return response.data;
    },
  });

  const createMutation = useMutation({
    mutationFn: postsApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] });
      setOpen(false);
      setFormData({ title: '', content: '', platform: 'telegram', scheduled_at: '' });
    },
  });

  const deleteMutation = useMutation({
    mutationFn: postsApi.delete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] });
    },
  });

  const publishMutation = useMutation({
    mutationFn: postsApi.publish,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] });
    },
  });

  const analyzeMutation = useMutation({
    mutationFn: async (id: number) => {
      const response = await postsApi.analyze(id);
      return response.data;
    },
    onSuccess: (data) => {
      setAnalysis(data);
    },
  });

  const handleSubmit = () => {
    createMutation.mutate(formData);
  };

  const handleAnalyze = async (post: any) => {
    const result = await analyticsApi.analyzeText(post.content);
    setAnalysis(result.data);
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" fontWeight="bold">Посты</Typography>
        <Button variant="contained" startIcon={<AddIcon />} onClick={() => setOpen(true)}>
          Создать пост
        </Button>
      </Box>

      <Grid container spacing={2}>
        {posts?.map((post) => (
          <Grid size={{ xs: 12, md: 6 }} key={post.id}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                  <Typography variant="h6" gutterBottom>{post.title}</Typography>
                  <Chip label={post.status} size="small" color={post.status === 'published' ? 'success' : 'default'} />
                </Box>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                  {post.content.substring(0, 150)}...
                </Typography>
                <Box sx={{ display: 'flex', gap: 1 }}>
                  <Chip label={post.platform} size="small" variant="outlined" />
                  {post.analytics && (
                    <>
                      <Chip label={`👁 ${post.analytics.views}`} size="small" />
                      <Chip label={`❤️ ${post.analytics.likes}`} size="small" />
                    </>
                  )}
                </Box>
                <Box sx={{ mt: 2, display: 'flex', gap: 1 }}>
                  <IconButton size="small" onClick={() => handleAnalyze(post)}>
                    <AutoFixHighIcon fontSize="small" />
                  </IconButton>
                  {post.status !== 'published' && (
                    <IconButton size="small" onClick={() => publishMutation.mutate(post.id)}>
                      <PublishIcon fontSize="small" />
                    </IconButton>
                  )}
                  <IconButton size="small" color="error" onClick={() => deleteMutation.mutate(post.id)}>
                    <DeleteIcon fontSize="small" />
                  </IconButton>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Create Post Dialog */}
      <Dialog open={open} onClose={() => setOpen(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Создать пост</DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            label="Заголовок"
            value={formData.title}
            onChange={(e) => setFormData({ ...formData, title: e.target.value })}
            sx={{ mb: 2, mt: 1 }}
          />
          <TextField
            fullWidth
            label="Содержание"
            multiline
            rows={6}
            value={formData.content}
            onChange={(e) => setFormData({ ...formData, content: e.target.value })}
            sx={{ mb: 2 }}
          />
          <FormControl fullWidth sx={{ mb: 2 }}>
            <InputLabel>Платформа</InputLabel>
            <Select
              value={formData.platform}
              label="Платформа"
              onChange={(e) => setFormData({ ...formData, platform: e.target.value })}
            >
              <MenuItem value="telegram">Telegram</MenuItem>
              <MenuItem value="vkontakte">ВКонтакте</MenuItem>
              <MenuItem value="custom">Другое</MenuItem>
            </Select>
          </FormControl>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Отмена</Button>
          <Button variant="contained" onClick={handleSubmit}>Создать</Button>
        </DialogActions>
      </Dialog>

      {/* Analysis Dialog */}
      {analysis && (
        <Dialog open={!!analysis} onClose={() => setAnalysis(null)} maxWidth="sm" fullWidth>
          <DialogTitle>AI Анализ текста</DialogTitle>
          <DialogContent>
            {analysis.grammar_issues?.length > 0 && (
              <Box sx={{ mb: 2 }}>
                <Typography variant="subtitle2" color="error">Проблемы:</Typography>
                {analysis.grammar_issues.map((issue: string, i: number) => (
                  <Typography key={i} variant="body2" color="error">• {issue}</Typography>
                ))}
              </Box>
            )}
            {analysis.style_suggestions?.length > 0 && (
              <Box sx={{ mb: 2 }}>
                <Typography variant="subtitle2" color="warning.main">Рекомендации:</Typography>
                {analysis.style_suggestions.map((suggestion: string, i: number) => (
                  <Typography key={i} variant="body2">• {suggestion}</Typography>
                ))}
              </Box>
            )}
            <Typography variant="subtitle2">Варианты заголовков:</Typography>
            {analysis.title_variants?.map((title: string, i: number) => (
              <Chip key={i} label={title} size="small" sx={{ m: 0.5 }} />
            ))}
            <Box sx={{ mt: 2 }}>
              <Typography variant="body2">
                Читаемость: {analysis.readability_score?.toFixed(1)}% | 
                Тональность: {analysis.sentiment}
              </Typography>
            </Box>
          </DialogContent>
          <DialogActions>
            <Button onClick={() => setAnalysis(null)}>Закрыть</Button>
          </DialogActions>
        </Dialog>
      )}
    </Box>
  );
}
