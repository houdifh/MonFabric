[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared #"SalesLakehouse_DEV (2)" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "0f7d19c4-9aa1-44d9-a842-28b836d584d8"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "1b9f50b2-ae08-4573-8ec6-4a4c7309b441"]}[Data]
in
  #"Navigation 1";
