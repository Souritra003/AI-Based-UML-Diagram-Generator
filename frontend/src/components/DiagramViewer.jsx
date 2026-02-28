import React, { useState, useEffect } from 'react'
import { Eye, Download, Edit2, Trash2 } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiClient } from '../services/api'
import { useStore } from '../store'

export default function DiagramViewer({ diagram }) {
  const [plantumlCode, setPlantumlCode] = useState('')
  const [xmlCode, setXmlCode] = useState('')
  const [activeTab, setActiveTab] = useState('overview')
  const [isEditing, setIsEditing] = useState(false)
  const updateDiagram = useStore((state) => state.updateDiagram)

  useEffect(() => {
    if (diagram) {
      loadDiagramData()
    }
  }, [diagram])

  const loadDiagramData = async () => {
    try {
      const [plantuml, xml] = await Promise.all([
        apiClient.getPlantUML(diagram.id),
        apiClient.getXML(diagram.id),
      ])
      
      setPlantumlCode(plantuml.data.plantuml_code)
      setXmlCode(xml.data.xml_code)
    } catch (error) {
      toast.error('Failed to load diagram data')
    }
  }

  const downloadDiagram = (format) => {
    try {
      let content, filename, type
      
      if (format === 'plantuml') {
        content = plantumlCode
        filename = `diagram_${diagram.id}.puml`
        type = 'text/plain'
      } else if (format === 'xml') {
        content = xmlCode
        filename = `diagram_${diagram.id}.xml`
        type = 'application/xml'
      }
      
      const element = document.createElement('a')
      element.setAttribute('href', `data:${type};charset=utf-8,${encodeURIComponent(content)}`)
      element.setAttribute('download', filename)
      element.style.display = 'none'
      document.body.appendChild(element)
      element.click()
      document.body.removeChild(element)
      
      toast.success(`Downloaded ${format.toUpperCase()}`)
    } catch (error) {
      toast.error('Download failed')
    }
  }

  if (!diagram) {
    return <div className="p-8 text-center text-gray-500">Select a diagram to view</div>
  }

  return (
    <div className="space-y-4">
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex justify-between items-start mb-4">
          <div>
            <h2 className="text-2xl font-bold text-gray-800">
              {diagram.title}
            </h2>
            <div className="mt-2 flex gap-4 text-sm text-gray-600">
              <span>Overall Confidence: {(diagram.overall_confidence * 100).toFixed(1)}%</span>
              <span>Components: {diagram.components?.length || 0}</span>
              <span>Relationships: {diagram.relationships?.length || 0}</span>
            </div>
          </div>
          <div className="flex gap-2">
            <button
              onClick={() => downloadDiagram('plantuml')}
              className="p-2 hover:bg-gray-100 rounded-lg transition"
              title="Download PlantUML"
            >
              <Download className="w-5 h-5 text-blue-600" />
            </button>
            <button
              onClick={() => downloadDiagram('xml')}
              className="p-2 hover:bg-gray-100 rounded-lg transition"
              title="Download XML"
            >
              <Download className="w-5 h-5 text-green-600" />
            </button>
            <button
              onClick={() => setIsEditing(!isEditing)}
              className="p-2 hover:bg-gray-100 rounded-lg transition"
              title="Edit diagram"
            >
              <Edit2 className="w-5 h-5 text-orange-600" />
            </button>
          </div>
        </div>

        {/* Tabs */}
        <div className="flex gap-4 border-b mb-4">
          {['overview', 'components', 'relationships', 'plantuml', 'xml'].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-4 py-2 font-medium capitalize transition ${
                activeTab === tab
                  ? 'border-b-2 border-blue-600 text-blue-600'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              {tab}
            </button>
          ))}
        </div>

        {/* Tab Content */}
        <div className="mt-4">
          {activeTab === 'overview' && (
            <div className="space-y-2">
              <p className="text-gray-700">
                <strong>Diagram Type:</strong> {diagram.diagram_type}
              </p>
              <p className="text-gray-700">
                <strong>ID:</strong> <code className="bg-gray-100 px-2 py-1">{diagram.id}</code>
              </p>
            </div>
          )}

          {activeTab === 'components' && (
            <div className="space-y-3">
              {diagram.components?.map((comp) => (
                <div key={comp.id} className="border rounded-lg p-3 hover:bg-gray-50">
                  <div className="flex justify-between items-start">
                    <div>
                      <h4 className="font-semibold text-gray-800">{comp.name}</h4>
                      <p className="text-sm text-gray-600">{comp.type}</p>
                      {comp.attributes && comp.attributes.length > 0 && (
                        <div className="mt-2">
                          <p className="text-sm font-medium text-gray-700">Attributes:</p>
                          <ul className="text-sm text-gray-600 ml-4 list-disc">
                            {comp.attributes.map((attr, idx) => (
                              <li key={idx}>{attr}</li>
                            ))}
                          </ul>
                        </div>
                      )}
                      {comp.methods && comp.methods.length > 0 && (
                        <div className="mt-2">
                          <p className="text-sm font-medium text-gray-700">Methods:</p>
                          <ul className="text-sm text-gray-600 ml-4 list-disc">
                            {comp.methods.map((method, idx) => (
                              <li key={idx}>{method}()</li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                    <div className="text-right">
                      <span className="inline-block bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-medium">
                        {(comp.confidence_score * 100).toFixed(1)}% confidence
                      </span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === 'relationships' && (
            <div className="space-y-3">
              {diagram.relationships?.map((rel) => (
                <div key={rel.id} className="border rounded-lg p-3 hover:bg-gray-50">
                  <p className="text-gray-800">
                    <span className="font-semibold">{rel.from_component}</span>
                    <span className="text-gray-500 mx-2">
                      {rel.relationship_type === 'inheritance' && '→ (inherits)'}
                      {rel.relationship_type === 'association' && '-- (associated)'}
                      {rel.relationship_type === 'aggregation' && '<>-- (aggregates)'}
                      {rel.relationship_type === 'composition' && '◆-- (composes)'}
                      {rel.relationship_type === 'dependency' && '..> (depends on)'}
                    </span>
                    <span className="font-semibold">{rel.to_component}</span>
                  </p>
                  <div className="mt-2 text-sm text-gray-600">
                    <span className="inline-block bg-green-100 text-green-800 px-2 py-1 rounded">
                      {(rel.confidence_score * 100).toFixed(1)}% confidence
                    </span>
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === 'plantuml' && (
            <div className="bg-gray-900 rounded-lg p-4">
              <pre className="text-sm text-gray-100 font-mono overflow-x-auto">
                {plantumlCode}
              </pre>
            </div>
          )}

          {activeTab === 'xml' && (
            <div className="bg-gray-900 rounded-lg p-4">
              <pre className="text-sm text-gray-100 font-mono overflow-x-auto max-h-96">
                {xmlCode}
              </pre>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
