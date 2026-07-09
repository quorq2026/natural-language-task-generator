import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import TaskForm from '../components/TaskForm';
import TaskPreview from '../components/TaskPreview';
import api from '../services/api';

const TaskGenerator = () => {
  const [loading, setLoading] = useState(false);
  const [generatedTasks, setGeneratedTasks] = useState(null);
  const [currentTaskId, setCurrentTaskId] = useState(null);
  const navigate = useNavigate();

  const handleGenerateTasks = async (useCase) => {
    setLoading(true);
    try {
      const response = await api.post('/tasks/generate', { use_case: useCase });
      setGeneratedTasks(response.data.items);
      setCurrentTaskId(response.data.task_id);
      toast.success('Tasks generated successfully!');
    } catch (error) {
      toast.error('Failed to generate tasks: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const handleConfirm = () => {
    navigate(`/tasks/${currentTaskId}`);
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div>
        <TaskForm onSubmit={handleGenerateTasks} loading={loading} />
      </div>
      <div>
        {generatedTasks && (
          <TaskPreview tasks={generatedTasks} onConfirm={handleConfirm} />
        )}
      </div>
    </div>
  );
};

export default TaskGenerator;
