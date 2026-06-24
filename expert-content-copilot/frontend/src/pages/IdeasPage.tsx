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
import { ideasApi } from '../services/api';
import AddIcon from '@mui/icons-material/Add';
import DeleteIcon from '@mui/icons-material/Delete';
import TransformIcon from '@mui/icons-material/Transform';

const statusColors: Record<string, 'default' | 'warning' | 'success'> = {
  idea: 'default',
  in_work: 'warning',
  published: 'success',
};

export default function IdeasPage() {
  const [open, setOpen] = useState(false);
  const [formData, setFormData] = useState({ title: '', description: '', category: '', tags: '' });
  const queryClient = useQueryClient();

  const { data: ideas } = useQuery({
    queryKey: ['ideas'],
    queryFn: async () => {
      const response = await ideasApi.getAll();
      return response.data;
    },
  });

  const createMutation = useMutation({
    mutationFn: ideasApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ideas'] });
      setOpen(false);
      setFormData({ title: '', description: '', category: '', tags: '' });
    },
  });

  const deleteMutation = useMutation({
    mutationFn: ideasApi.delete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ideas'] });
    },
  });

  const convertMutation = useMutation({
    mutationFn: ideasApi.convert,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ideas'] });
    },
  });

  const handleSubmit = () => {
    createMutation.mutate(formData);
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" fontWeight="bold">Идеи контента</Typography>
        <Button variant="contained" startIcon={<AddIcon />} onClick={() => setOpen(true)}>
          Добавить идею
        </Button>
      </Box>

      <Grid container spacing={2}>
        {ideas?.map((idea) => (
          <Grid size={{ xs: 12, md: 4 }} key={idea.id}>
            <Card sx={{ height: '100%' }}>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 1 }}>
                  <Typography variant="h6">{idea.title}</Typography>
                  <Chip 
                    label={idea.status} 
                    size="small" 
                    color={statusColors[idea.status] || 'default'} 
                  />
                </Box>
                {idea.description && (
                  <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                    {idea.description}
                  </Typography>
                )}
                {idea.category && (
                  <Chip label={idea.category} size="small" variant="outlined" sx={{ mr: 1 }} />
                )}
                {idea.tags && (
                  <Chip label={idea.tags} size="small" variant="outlined" />
                )}
                <Box sx={{ mt: 2, display: 'flex', gap: 1 }}>
                  {idea.status === 'idea' && (
                    <IconButton 
                      size="small" 
                      color="warning"
                      onClick={() => convertMutation.mutate(idea.id)}
                      title="Взять в работу"
                    >
                      <TransformIcon fontSize="small" />
                    </IconButton>
                  )}
                  <IconButton 
                    size="small" 
                    color="error"
                    onClick={() => deleteMutation.mutate(idea.id)}
                  >
                    <DeleteIcon fontSize="small" />
                  </IconButton>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Create Idea Dialog */}
      <Dialog open={open} onClose={() => setOpen(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Новая идея</DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            label="Название"
            value={formData.title}
            onChange={(e) => setFormData({ ...formData, title: e.target.value })}
            sx={{ mb: 2, mt: 1 }}
          />
          <TextField
            fullWidth
            label="Описание"
            multiline
            rows={4}
            value={formData.description}
            onChange={(e) => setFormData({ ...formData, description: e.target.value })}
            sx={{ mb: 2 }}
          />
          <TextField
            fullWidth
            label="Категория"
            value={formData.category}
            onChange={(e) => setFormData({ ...formData, category: e.target.value })}
            sx={{ mb: 2 }}
          />
          <TextField
            fullWidth
            label="Теги (через запятую)"
            value={formData.tags}
            onChange={(e) => setFormData({ ...formData, tags: e.target.value })}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Отмена</Button>
          <Button variant="contained" onClick={handleSubmit}>Создать</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}
