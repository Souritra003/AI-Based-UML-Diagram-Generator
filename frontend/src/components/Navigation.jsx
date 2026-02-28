import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { BarChart3, Layout, Github } from 'lucide-react'

export default function Navigation() {
  const location = useLocation()

  const isActive = (path) => location.pathname === path

  return (
    <nav className="bg-gray-900 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo & Brand */}
          <Link to="/" className="flex items-center gap-3 hover:opacity-80 transition">
            <BarChart3 className="w-8 h-8 text-blue-400" />
            <div>
              <h1 className="text-xl font-bold">UML Generator</h1>
              <p className="text-xs text-gray-400">AI-Powered Diagram Creator</p>
            </div>
          </Link>

          {/* Navigation Links */}
          <div className="flex items-center gap-6">
            <Link
              to="/"
              className={`flex items-center gap-2 px-4 py-2 rounded-lg transition ${
                isActive('/')
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-300 hover:bg-gray-800'
              }`}
            >
              <Layout className="w-4 h-4" />
              Upload
            </Link>

            <Link
              to="/gallery"
              className={`flex items-center gap-2 px-4 py-2 rounded-lg transition ${
                isActive('/gallery')
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-300 hover:bg-gray-800'
              }`}
            >
              <BarChart3 className="w-4 h-4" />
              Gallery
            </Link>

            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="text-gray-300 hover:text-white transition"
              title="View on GitHub"
            >
              <Github className="w-5 h-5" />
            </a>
          </div>
        </div>
      </div>
    </nav>
  )
}
