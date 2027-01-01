
import { lazy, Suspense } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router"
// import HomePage from "./pages/HomePage";

const AuthPage  = lazy(() => import("@/pages/AuthPage"))
const HomePage  = lazy(() => import("@/pages/HomePage"))

function App() {

  return (
    <BrowserRouter>
      <Suspense fallback={<div>Loading</div>}>
      <Routes>
        <Route path="/auth" element={<AuthPage/>}/>
        <Route path="/" element={<HomePage/>}/>
      </Routes>
      </Suspense>
    </BrowserRouter>
  )
}

export default App;
