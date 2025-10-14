query = '''SELECT
  h.id,
  h.City,
  h.Area,
  i.INDIVIDUAL_ID,
  i.STRATA_WEIGHT,
  i.Age_in_years,
  i.Sex,
  i.Education,
  v1.CH1 as day1_CH1,
  v1.CH2 as day1_CH2,
  v1.CH3 as day1_CH3,
  v1.CH4 as day1_CH4,
  v1.CH5 as day1_CH5,

  v2.CH1 as day2_CH1,
  v2.CH2 as day2_CH2,
  v2.CH3 as day2_CH3,
  v2.CH4 as day2_CH4,
  v2.CH5 as day2_CH5,

  v3.CH1 as day3_CH1,
  v3.CH2 as day3_CH2,
  v3.CH3 as day3_CH3,
  v3.CH4 as day3_CH4,
  v3.CH5 as day3_CH5

FROM
  HouseHoldTable AS h
INNER JOIN
  IndividualDetails AS i
  ON h.id = i.HH_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5  
  FROM ViewershipDataDay1
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v1 
ON h.id = v1.HH_ID 
AND i.INDIVIDUAL_ID = v1.INDIVIDUAL_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5
  FROM ViewershipDataDay2
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v2 
ON h.id = v2.HH_ID 
AND i.INDIVIDUAL_ID = v2.INDIVIDUAL_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5
  FROM ViewershipDataDay3
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v3 
ON h.id = v3.HH_ID 
AND i.INDIVIDUAL_ID = v3.INDIVIDUAL_ID

'''
