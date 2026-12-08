// ProfilePage.tsx
import React from 'react';
import { useParams } from 'react-router-dom';
import './ProfilePage.css';

import ProfileBanner from './ProfileBanner';
import TopPicksRow from './TopPicksRow';
import ContinueWatching from './ContinueWatching';
import GithubProjectsRow from './GithubProjectsRow';
import { profileBannerData, profiles, PROFILE_NAMES } from '../data/constants';
import { ProfileType } from '../types';

const ProfilePage: React.FC = () => {
  const { profileName } = useParams<{ profileName: string }>();

  const profile = PROFILE_NAMES.includes(profileName as ProfileType)
    ? (profileName as ProfileType)
    : 'Recruiter';

  const currentProfile = profiles.find(p => p.name === profile);
  const backgroundGif = currentProfile?.backgroundGif || '';

  return (
    <>
      <div
        className="profile-page"
        style={{
          backgroundImage: `linear-gradient(to top, rgba(20,20,20,1) 0%, rgba(20,20,20,0.2) 45%, rgba(0,0,0,0.35) 100%), url(${backgroundGif}), radial-gradient(circle at 75% 30%, #4a0a10 0%, #141414 65%)`,
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          backgroundRepeat: 'no-repeat',
        }}
      >
        <ProfileBanner bannerData={profileBannerData} />
      </div>
      <GithubProjectsRow />
      <TopPicksRow profile={profile} />
      <ContinueWatching profile={profile} />
    </>
  );
};

export default ProfilePage;
