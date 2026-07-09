import React from 'react';
import { FaCheck } from 'react-icons/fa6';

const TaskPreview = ({ tasks, onConfirm }) => {
  return (
    <div className="bg-white p-6 rounded-lg shadow-md">
      <h2 className="text-2xl font-bold mb-4">Generated Tasks</h2>
      <div className="space-y-3 mb-6">
        {tasks.map((task, idx) => (
          <div key={idx} className="p-3 bg-gray-50 border border-gray-200 rounded-lg">
            <h3 className="font-semibold text-gray-800">{task.title}</h3>
            <p className="text-sm text-gray-600 mt-1">{task.description}</p>
            <div className="flex items-center gap-3 mt-2 text-xs text-gray-500">
              <span className={`px-2 py-1 rounded ${task.priority === 'high' ? 'bg-red-100 text-red-700' : task.priority === 'medium' ? 'bg-yellow-100 text-yellow-700' : 'bg-green-100 text-green-700'}`}>
                {task.priority}
              </span>
              <span>{task.estimated_hours}h estimated</span>
            </div>
          </div>
        ))}
      </div>
      <button
        onClick={onConfirm}
        className="w-full bg-green-600 hover:bg-green-700 text-white font-semibold py-2 px-4 rounded-lg flex items-center justify-center gap-2 transition"
      >
        <FaCheck /> Confirm & Continue
      </button>
    </div>
  );
};

export default TaskPreview;
