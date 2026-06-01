import React, { useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import axios from 'axios'

export default function Upload() {
  const onDrop = useCallback(async (acceptedFiles) => {
    const form = new FormData()
    form.append('file', acceptedFiles[0])
    try {
      await axios.post('http://localhost:8000/upload', form, { headers: { 'Content-Type': 'multipart/form-data', Authorization: 'Bearer <token>' } })
      alert('Uploaded')
    } catch (e) {
      alert('Upload failed')
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({ onDrop })

  return (
    <div className="p-4 border rounded">
      <h3 className="font-medium mb-2">Upload Documents</h3>
      <div {...getRootProps()} className="p-6 border-2 border-dashed rounded text-center">
        <input {...getInputProps()} />
        {isDragActive ? <p>Drop the files here ...</p> : <p>Drag & drop files, or click to select</p>}
      </div>
    </div>
  )
}
