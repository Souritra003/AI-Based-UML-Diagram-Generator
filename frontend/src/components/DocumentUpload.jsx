import React, { useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, File } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiClient } from '../services/api'
import { useStore } from '../store'

export default function DocumentUpload() {
  const setLoading = useStore((state) => state.setLoading)
  const addDocument = useStore((state) => state.addDocument)

  const onDrop = useCallback(async (acceptedFiles) => {
    if (acceptedFiles.length === 0) return

    const file = acceptedFiles[0]
    
    // Check file type
    const validTypes = ['.pdf', '.docx', '.txt', '.doc']
    const fileExt = '.' + file.name.split('.').pop().toLowerCase()
    
    if (!validTypes.includes(fileExt)) {
      toast.error('Invalid file type. Supported: PDF, DOCX, TXT, DOC')
      return
    }

    setLoading(true)
    try {
      const response = await apiClient.uploadDocument(file)
      
      if (response.status === 200) {
        toast.success('Document uploaded successfully!')
        addDocument({
          id: response.data.document_id,
          filename: response.data.filename,
          uploadTime: new Date().toLocaleString(),
          status: 'uploaded',
        })
      }
    } catch (error) {
      toast.error(`Upload failed: ${error.response?.data?.detail || error.message}`)
    } finally {
      setLoading(false)
    }
  }, [setLoading, addDocument])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'text/plain': ['.txt'],
    },
  })

  return (
    <div
      {...getRootProps()}
      className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition ${
        isDragActive
          ? 'border-blue-500 bg-blue-50'
          : 'border-gray-300 hover:border-gray-400'
      }`}
    >
      <input {...getInputProps()} />
      <Upload className="mx-auto w-12 h-12 text-gray-400 mb-3" />
      <p className="text-lg font-medium text-gray-700">
        {isDragActive ? 'Drop your document here' : 'Drag & drop your SRS document'}
      </p>
      <p className="text-sm text-gray-500 mt-2">
        Supported formats: PDF, DOCX, TXT, DOC (max 10MB)
      </p>
    </div>
  )
}
