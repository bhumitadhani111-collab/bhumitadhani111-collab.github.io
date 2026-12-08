import React, { useEffect, useLayoutEffect } from 'react';
import { Routes, Route, useLocation } from 'react-router-dom';
import { AnimatePresence } from 'framer-motion';
import NetflixTitle from './NetflixTitle';
import ProfilePage from './profilePage/profilePage';
import Browse from './browse/browse';
import WorkExperience from './pages/WorkExperience';
import Skills from './pages/Skills';
import Projects from './pages/Projects';
import ContactMe from './pages/ContactMe';
import { githubProjectsData, GITHUB_URL } from './data/constants';
import Layout from './Layout';
import PageTransition from './components/PageTransition';

/** Reset the document scroll position whenever the active route changes. */
const ScrollToTop: React.FC = () => {
  const { pathname } = useLocation();

  useEffect(() => {
    // Prevent the browser from restoring the previous scroll position during
    // client-side route changes or when navigating back/forward.
    const previousScrollRestoration = window.history.scrollRestoration;
    window.history.scrollRestoration = 'manual';

    return () => {
      window.history.scrollRestoration = previousScrollRestoration;
    };
  }, []);

  useLayoutEffect(() => {
    window.scrollTo({ top: 0, left: 0, behavior: 'auto' });
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;
  }, [pathname]);

  return null;
};

const App: React.FC = () => {
  const location = useLocation();

  return (
    <>
      <ScrollToTop />
      <AnimatePresence mode="wait">
        <Routes location={location} key={location.pathname}>
          <Route path="/" element={<PageTransition><NetflixTitle /></PageTransition>} />
          <Route path="/browse" element={<PageTransition><Browse /></PageTransition>} />
          <Route path="/profile/:profileName" element={<Layout><ProfilePage /></Layout>} />
          <Route path="/work-experience" element={<Layout><WorkExperience /></Layout>} />
          <Route path="/skills" element={<Layout><Skills /></Layout>} />
          <Route path="/projects" element={<Layout><Projects heading="Case Studies" intro="Products I have led at Adobe, Flipkart and Cloudsphere IT Labs, and what they moved." /></Layout>} />
          <Route
            path="/github-projects"
            element={
              <Layout>
                <Projects
                  items={githubProjectsData}
                  heading="GitHub Projects"
                  intro={<>Small data and AI tools I build alongside my product work. All source is on <a href={GITHUB_URL} target="_blank" rel="noopener noreferrer">GitHub</a>.</>}
                />
              </Layout>
            }
          />
          <Route path="/contact-me" element={<Layout><ContactMe /></Layout>} />
          <Route path="*" element={<PageTransition><NetflixTitle /></PageTransition>} />
        </Routes>
      </AnimatePresence>
    </>
  );
};

export default App;
