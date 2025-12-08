import React from 'react'
import { Link } from 'react-router-dom'

export default function Navbar(){
  return (
    <div className="navbar">
      <div className="brand">FitTrack</div>
      <div className="nav-links">
        <Link to="/">Dashboard</Link>
        <Link to="/workouts">Workouts</Link>
        <Link to="/progress">Progress</Link>
        <Link to="/profile">Profile</Link>
      </div>
    </div>
  )
}
