import React from 'react';
import { Link } from 'react-router-dom';
import { FaHome, FaListCheck } from 'react-icons/fa6';

const Navbar = () => {
  return (
    <nav className="bg-white shadow-md">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2 text-2xl font-bold text-blue-600">
            <FaListCheck /> Task Generator
          </Link>
          <div className="flex items-center gap-6">
            <Link to="/" className="flex items-center gap-2 text-gray-700 hover:text-blue-600">
              <FaHome /> Generate
            </Link>
            <Link to="/tasks" className="flex items-center gap-2 text-gray-700 hover:text-blue-600">
              <FaListCheck /> My Tasks
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
