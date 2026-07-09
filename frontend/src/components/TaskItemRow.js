import React, { useState } from 'react';
import { FaChevronDown, FaChevronUp, FaUser } from 'react-icons/fa6';

const TaskItemRow = ({ item, users, onAssign }) => {
  const [expanded, setExpanded] = useState(false);
  const [selectedUser, setSelectedUser] = useState(item.assignee || '');

  const handleAssignChange = (e) => {
    const newAssignee = e.target.value;
    setSelectedUser(newAssignee);
    onAssign(item.id, newAssignee);
  };

  return (
    <div className="p-4 hover:bg-gray-50">
      <div className="flex items-center justify-between">
        <div className="flex-1">
          <button
            onClick={() => setExpanded(!expanded)}
            className="flex items-center gap-2 w-full text-left"
          >
            {expanded ? <FaChevronUp /> : <FaChevronDown />}
            <h3 className="font-semibold text-gray-800">{item.title}</h3>
          </button>
        </div>
        <select
          value={selectedUser}
          onChange={handleAssignChange}
          className="ml-2 px-3 py-1 border border-gray-300 rounded text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
        >
          <option value="">Select user</option>
          {users.map(user => (
            <option key={user.username} value={user.username}>
              {user.display_name || user.username}
            </option>
          ))}
        </select>
      </div>
      {expanded && (
        <div className="mt-3 pl-6 text-sm text-gray-600">
          <p>{item.description}</p>
          <div className="flex items-center gap-3 mt-2 text-xs text-gray-500">
            <span className={`px-2 py-1 rounded ${item.priority === 'high' ? 'bg-red-100 text-red-700' : item.priority === 'medium' ? 'bg-yellow-100 text-yellow-700' : 'bg-green-100 text-green-700'}`}>
              {item.priority}
            </span>
            {item.jira_key && <span className="font-mono bg-blue-100 text-blue-700 px-2 py-1 rounded">{item.jira_key}</span>}
          </div>
        </div>
      )}
    </div>
  );
};

export default TaskItemRow;
