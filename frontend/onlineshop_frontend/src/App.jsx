import Heading from './components/Heading.jsx';
import Mainpage from './components/Mainpage.jsx';
import Menubar from './components/Menubar.jsx';
import './App.css';
function App(){
  return(
    <div className='app'>
      <h2>
        <Heading/>
        <Menubar/>
        <Mainpage/>
        
      </h2>
    </div>
  );
}
export default App