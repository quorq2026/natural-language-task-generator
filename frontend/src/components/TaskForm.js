import React, { useState } from 'react';
import { FaPaperPlane } from 'react-icons/fa6';

const TaskForm = ({ onSubmit, loading }) => {
  const [useCase, setUseCase] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (useCase.trim()) {
      onSubmit(useCase);
      setUseCase('');
    }
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow-md">
      <h2 className="text-2xl font-bold mb-4">Generate Tasks</h2>
      <form onSubmit={handleSubmit}>
        <div className="mb-4">
          <label className="block text-sm font-semibold mb-2">Describe your use case:</label>
          <textarea
            value={useCase}
            onChange={(e) => setUseCase(e.target.value)}
            placeholder="Example: We need to build a user authentication system with login, signup, and password reset functionality..."
            className="w-full h-32 p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={loading}
          />
        </div>
        <button
          type="submit"
          disabled={loading || !useCase.trim()}
          className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-2 px-4 rounded-lg flex items-center justify-center gap-2 transition"
        >
          <FaPaperPlane /> {loading ? 'Generating...' : 'Generate Tasks'}
        </button>
      </form>
    </div>
  );
};

export default TaskForm;
