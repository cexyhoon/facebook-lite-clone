.class public Lcom/facebook/lite/ClientApplicationSplittedShell;
.super Landroid/app/Application;
.source ""


# instance fields
.field public final A00:[Z

.field public volatile A01:LX/00S;


# direct methods
.method public constructor <init>()V
    .locals 1

    .line 0
    invoke-direct {p0}, Landroid/app/Application;-><init>()V

    .line 1
    .line 2
    .line 3
    const/4 v0, 0x2

    .line 4
    new-array v0, v0, [Z

    .line 5
    .line 6
    fill-array-data v0, :array_0

    .line 7
    .line 8
    .line 9
    iput-object v0, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00:[Z

    .line 10
    .line 11
    return-void

    .line 12
    :array_0
    .array-data 1
        0x0t
        0x0t
    .end array-data
    .line 13
    .line 14
    .line 15
    .line 16
    .line 17
    .line 18
    .line 19
    .line 20
    .line 21
    .line 22
    .line 23
    .line 24
    .line 25
    .line 26
.end method

.method public static A00(Ljava/lang/String;)V
    .locals 1

    .line 0
    const-string v0, "ClientApplicationSplittedShell."

    .line 1
    .line 2
    invoke-static {v0, p0}, LX/000;->A05(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    .line 3
    .line 4
    .line 5
    move-result-object p0

    .line 6
    sget-object v0, LX/05f;->A03:Ljava/lang/reflect/Method;

    .line 7
    .line 8
    invoke-static {p0}, Landroid/os/Trace;->beginSection(Ljava/lang/String;)V

    .line 9
    .line 10
    .line 11
    return-void
    .line 12
    .line 13
    .line 14
    .line 15
    .line 16
    .line 17
    .line 18
.end method


# virtual methods
.method public final attachBaseContext(Landroid/content/Context;)V
    .locals 13

    .line 11819
    invoke-super {p0, p1}, Landroid/content/ContextWrapper;->attachBaseContext(Landroid/content/Context;)V

    .line 11820
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    move-result-wide v9

    invoke-static {v9, v10}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v8

    .line 11821
    invoke-static {}, LX/0AH;->A02()V

    .line 11822
    const/16 v6, 0x3d

    .line 11823
    const/4 v3, 0x0

    .line 11824
    invoke-static {p0, v6, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v2

    .line 11825
    invoke-static {p0, v6, v3}, LX/0AH;->A04(Landroid/content/Context;IZ)V

    .line 11826
    const-string v5, "275254692598279"

    .line 11827
    if-eqz v2, :cond_5

    const/4 v0, 0x2

    new-instance v7, LX/0CF;

    invoke-direct {v7, p0, v0}, LX/0CF;-><init>(Ljava/lang/Object;I)V

    new-instance v4, LX/0CH;

    invoke-direct {v4, p0, v0}, LX/0CH;-><init>(Landroid/app/Application;I)V

    const/4 v1, 0x3

    new-instance v0, LX/0CF;

    invoke-direct {v0, p0, v1}, LX/0CF;-><init>(Ljava/lang/Object;I)V

    .line 11828
    :goto_0
    invoke-static {p0, v5, v7, v4, v0}, LX/0B0;->A00(Landroid/app/Application;Ljava/lang/String;Ljava/util/concurrent/Callable;Ljava/util/concurrent/Callable;Ljava/util/concurrent/Callable;)V

    .line 11829
    sget-object v0, LX/0B0;->A03:LX/0B0;

    if-nez v0, :cond_0

    const/4 v0, 0x0

    .line 11830
    invoke-static {p0, v0, v0, v0, v0}, LX/0B0;->A00(Landroid/app/Application;Ljava/lang/String;Ljava/util/concurrent/Callable;Ljava/util/concurrent/Callable;Ljava/util/concurrent/Callable;)V

    .line 11831
    :cond_0
    sget-object v0, LX/0B0;->A03:LX/0B0;

    .line 11832
    const/4 v4, 0x1

    .line 11833
    iput-boolean v4, v0, LX/0B0;->A01:Z

    .line 11834
    new-instance v0, LX/0CF;

    invoke-direct {v0, p0, v4}, LX/0CF;-><init>(Ljava/lang/Object;I)V

    new-instance v1, Ljava/util/concurrent/FutureTask;

    invoke-direct {v1, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    .line 11835
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 11836
    new-instance v0, LX/09k;

    invoke-direct {v0}, LX/09k;-><init>()V

    sput-object v0, LX/09p;->A07:LX/09k;

    .line 11837
    invoke-static {p0}, LX/08L;->A02(Landroid/app/Application;)V

    .line 11838
    invoke-static {}, LX/0AH;->A02()V

    .line 11839
    const/16 v0, 0x68

    .line 11840
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11841
    sput-boolean v0, LX/06q;->A00:Z

    .line 11842
    const-string v0, "attachBaseContext"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11843
    sput-object v8, LX/09i;->A03:Ljava/lang/Long;

    .line 11844
    sget-object v0, LX/09i;->A02:Ljava/lang/Long;

    if-nez v0, :cond_1

    .line 11845
    invoke-static {}, Landroid/os/SystemClock;->elapsedRealtime()J

    move-result-wide v0

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v0

    sput-object v0, LX/09i;->A02:Ljava/lang/Long;

    .line 11846
    :cond_1
    sget-object v0, LX/09i;->A04:Ljava/lang/Long;

    if-nez v0, :cond_2

    .line 11847
    invoke-static {}, Landroid/os/SystemClock;->uptimeMillis()J

    move-result-wide v0

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v0

    sput-object v0, LX/09i;->A04:Ljava/lang/Long;

    .line 11848
    :cond_2
    invoke-static {}, LX/0AH;->A02()V

    .line 11849
    const/16 v0, 0x54

    .line 11850
    invoke-static {p0, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11851
    if-eqz v0, :cond_3

    .line 11852
    sput-wide v9, LX/09i;->A01:J

    .line 11853
    :cond_3
    invoke-static {}, LX/0AH;->A02()V

    .line 11854
    const/16 v0, 0x4a

    .line 11855
    invoke-static {p0, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11856
    if-eqz v0, :cond_4

    .line 11857
    sget-object v8, LX/0Ab;->A05:LX/0Ab;

    .line 11858
    invoke-static {}, LX/0AH;->A02()V

    const/16 v0, 0x4b

    .line 11859
    invoke-static {p0, v0, v3}, LX/0AH;->A00(Landroid/content/Context;II)I

    move-result v7

    .line 11860
    invoke-static {}, LX/0AH;->A02()V

    const/16 v1, 0x4c

    const/4 v0, 0x2

    .line 11861
    invoke-static {p0, v1, v0}, LX/0AH;->A00(Landroid/content/Context;II)I

    move-result v0

    .line 11862
    invoke-virtual {v8, v7, v0}, LX/0Ab;->A00(II)V

    .line 11863
    :cond_4
    const-string v0, "snapPerfStats"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11864
    new-instance v8, LX/09k;

    invoke-direct {v8}, LX/09k;-><init>()V

    sput-object v8, LX/09p;->A0C:LX/09k;

    goto :goto_1

    .line 11865
    :cond_5
    const/4 v1, 0x3

    new-instance v7, LX/0CH;

    invoke-direct {v7, p0, v1}, LX/0CH;-><init>(Landroid/app/Application;I)V

    const/4 v0, 0x4

    new-instance v4, LX/0CH;

    invoke-direct {v4, p0, v0}, LX/0CH;-><init>(Landroid/app/Application;I)V

    new-instance v0, LX/0CG;

    invoke-direct {v0, p0, v1}, LX/0CG;-><init>(Landroid/app/Application;I)V

    goto/16 :goto_0

    .line 11866
    :goto_1
    :try_start_0
    new-instance v0, LX/06j;

    invoke-direct {v0}, LX/06j;-><init>()V

    .line 11867
    invoke-virtual {v0}, LX/06j;->ACp()V

    .line 11868
    sput-object v0, LX/09p;->A03:LX/06i;
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_5

    .line 11869
    invoke-virtual {v8}, LX/09k;->close()V

    .line 11870
    sget-object v0, LX/05f;->A03:Ljava/lang/reflect/Method;

    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 11871
    const-string v0, "initErrorReporter"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11872
    new-instance v8, LX/09k;

    invoke-direct {v8}, LX/09k;-><init>()V

    sput-object v8, LX/09p;->A0A:LX/09k;

    .line 11873
    :try_start_1
    sget-object v0, LX/09i;->A04:Ljava/lang/Long;

    if-nez v0, :cond_6

    .line 11874
    invoke-static {}, Landroid/os/SystemClock;->uptimeMillis()J

    move-result-wide v0

    invoke-static {v0, v1}, Ljava/lang/Long;->valueOf(J)Ljava/lang/Long;

    move-result-object v0

    sput-object v0, LX/09i;->A04:Ljava/lang/Long;

    .line 11875
    :cond_6
    invoke-virtual {v0}, Ljava/lang/Number;->longValue()J

    move-result-wide v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_5

    .line 11876
    :try_start_2
    invoke-static {p0}, LX/07G;->A00(Landroid/content/Context;)Ljava/lang/String;

    move-result-object v7

    .line 11877
    sput-object v5, LX/08g;->A01:Ljava/lang/String;

    .line 11878
    sput-object p0, LX/08g;->A00:Landroid/app/Application;

    .line 11879
    new-instance v5, LX/0Bq;

    .line 11880
    invoke-direct {v5}, Ljava/lang/Object;-><init>()V

    .line 11881
    invoke-static {p0, v5, v0, v1}, LX/08s;->A02(Landroid/app/Application;LX/0Bp;J)V

    .line 11882
    sget-object v5, LX/08s;->A02:LX/09j;

    if-eqz v5, :cond_7

    .line 11883
    const/4 v1, 0x2

    new-instance v0, LX/0CP;

    invoke-direct {v0, p0, v1}, LX/0CP;-><init>(Ljava/lang/Object;I)V

    .line 11884
    iput-object v0, v5, LX/09j;->A04:LX/08l;

    .line 11885
    const/4 v1, 0x3

    new-instance v0, LX/0CP;

    invoke-direct {v0, p0, v1}, LX/0CP;-><init>(Ljava/lang/Object;I)V

    .line 11886
    iput-object v0, v5, LX/09j;->A09:LX/08l;

    .line 11887
    sget-object v1, LX/098;->A03:Ljava/util/concurrent/ExecutorService;

    .line 11888
    new-instance v0, LX/09e;

    invoke-direct {v0, p0, v7}, LX/09e;-><init>(Landroid/app/Application;Ljava/lang/String;)V

    .line 11889
    invoke-interface {v1, v0}, Ljava/util/concurrent/Executor;->execute(Ljava/lang/Runnable;)V

    .line 11890
    const-string v5, "EarlyErrorReporting"

    const-string v1, "Lacrima init done in EarlyErrorReporting for: %s"

    filled-new-array {v7}, [Ljava/lang/Object;

    move-result-object v0

    invoke-static {v5, v1, v0}, LX/07R;->A0K(Ljava/lang/String;Ljava/lang/String;[Ljava/lang/Object;)V

    goto :goto_2

    .line 11891
    :cond_7
    const-string v0, "Accessing LacrimaConfigBuilder before Lacrima init"

    .line 11892
    invoke-static {v0}, LX/000;->A02(Ljava/lang/String;)Ljava/lang/IllegalStateException;

    move-result-object v0

    .line 11893
    throw v0
    :try_end_2
    .catch Ljava/lang/Exception; {:try_start_2 .. :try_end_2} :catch_0
    .catchall {:try_start_2 .. :try_end_2} :catchall_5

    .line 11894
    :catch_0
    :try_start_3
    move-exception v5

    .line 11895
    invoke-static {p0}, LX/08g;->A01(Landroid/app/Application;)V

    .line 11896
    const-string v1, "Failed earlyErrorReporting init"

    invoke-static {p0, v5, v1}, LX/08g;->A02(Landroid/app/Application;Ljava/lang/Exception;Ljava/lang/String;)V

    .line 11897
    const-string v0, "EarlyErrorReporting"

    invoke-static {v0, v1, v5}, LX/07R;->A0C(Ljava/lang/String;Ljava/lang/String;Ljava/lang/Throwable;)V

    .line 11898
    :goto_2
    new-instance v7, LX/09O;

    invoke-direct {v7, p0}, LX/09O;-><init>(Landroid/app/Application;)V

    const-string v5, "client_id"

    .line 11899
    sget-boolean v0, LX/08s;->A03:Z

    if-eqz v0, :cond_8

    .line 11900
    const-class v0, LX/08a;

    monitor-enter v0

    monitor-exit v0

    .line 11901
    invoke-static {}, LX/08r;->A00()LX/08r;

    move-result-object v0

    .line 11902
    sget-object v1, LX/08r;->A03:Ljava/lang/Object;

    monitor-enter v1
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_5

    .line 11903
    :try_start_4
    iget-object v0, v0, LX/08r;->A00:Ljava/util/Map;

    invoke-interface {v0, v5, v7}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    .line 11904
    monitor-exit v1

    goto :goto_3

    :catchall_0
    move-exception v0

    monitor-exit v1
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_0

    .line 11905
    :try_start_5
    throw v0
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_5

    .line 11906
    :cond_8
    :goto_3
    invoke-virtual {v8}, LX/09k;->close()V

    .line 11907
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 11908
    const-string v0, "createProvidersAndEarlySocket"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11909
    iget-object v5, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00:[Z

    .line 11910
    sget-boolean v0, LX/07w;->A00:Z

    if-nez v0, :cond_1c

    .line 11911
    sput-boolean v4, LX/07w;->A00:Z

    .line 11912
    sget-boolean v0, LX/0AI;->A02:Z

    if-nez v0, :cond_1b

    .line 11913
    sput-boolean v4, LX/0AI;->A02:Z

    .line 11914
    invoke-virtual {p1}, Landroid/content/Context;->getPackageName()Ljava/lang/String;

    .line 11915
    new-instance v0, LX/0AI;

    invoke-direct {v0, p1}, LX/0AI;-><init>(Landroid/content/Context;)V

    sput-object v0, LX/0AI;->A01:LX/0AI;

    .line 11916
    new-instance v10, LX/09k;

    invoke-direct {v10}, LX/09k;-><init>()V

    sput-object v10, LX/09p;->A09:LX/09k;

    .line 11917
    :try_start_6
    invoke-static {}, LX/07E;->A00()LX/07E;

    move-result-object v0

    .line 11918
    iget-object v1, v0, LX/07E;->A01:Ljava/lang/String;

    .line 11919
    if-nez v1, :cond_9

    .line 11920
    const-string v1, "unknown"

    .line 11921
    :cond_9
    const-string v0, "unknown"

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_a

    .line 11922
    invoke-static {}, LX/07K;->A00()Landroid/util/Pair;

    move-result-object v0

    .line 11923
    iget-object v0, v0, Landroid/util/Pair;->first:Ljava/lang/Object;

    check-cast v0, Ljava/lang/String;

    if-eqz v0, :cond_b

    .line 11924
    invoke-virtual {v0}, Ljava/lang/String;->trim()Ljava/lang/String;

    move-result-object v1

    .line 11925
    :goto_4
    const-string v0, ":"

    invoke-virtual {v1, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z

    move-result v1

    const/4 v0, 0x1

    if-eqz v1, :cond_c

    goto :goto_5

    .line 11926
    :cond_a
    if-eqz v1, :cond_b

    goto :goto_4

    .line 11927
    :cond_b
    :goto_5
    const/4 v0, 0x0

    .line 11928
    :cond_c
    aput-boolean v0, v5, v3
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_4

    .line 11929
    :try_start_7
    invoke-static {}, LX/06I;->A00()LX/06I;

    move-result-object v0

    .line 11930
    invoke-virtual {v0, p1}, LX/06I;->A01(Landroid/content/Context;)Ljava/lang/Integer;

    move-result-object v0

    .line 11931
    invoke-static {v0}, LX/09N;->A00(Ljava/lang/Integer;)Z

    move-result v0

    .line 11932
    xor-int/lit8 v12, v0, 0x1

    goto :goto_6
    :try_end_7
    .catch LX/05l; {:try_start_7 .. :try_end_7} :catch_1
    .catchall {:try_start_7 .. :try_end_7} :catchall_4

    :catch_1
    const/4 v12, 0x0

    .line 11933
    :goto_6
    :try_start_8
    aput-boolean v12, v5, v4
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_4

    .line 11934
    invoke-virtual {v10}, LX/09k;->close()V

    .line 11935
    aget-boolean v11, v5, v3

    .line 11936
    invoke-static {}, LX/06h;->values()[LX/06h;

    move-result-object v10

    array-length v9, v10

    const/4 v8, 0x0

    :goto_7
    if-ge v8, v9, :cond_1a

    aget-object v7, v10, v8

    .line 11937
    sget-object v1, LX/06h;->A04:LX/06h;

    if-eq v7, v1, :cond_e

    .line 11938
    iget-boolean v0, v7, LX/06h;->A00:Z

    if-ne v0, v12, :cond_e

    iget-boolean v0, v7, LX/06h;->A01:Z

    if-ne v0, v11, :cond_e

    .line 11939
    sget-object v0, LX/06h;->A05:LX/06h;

    if-ne v7, v0, :cond_d

    .line 11940
    invoke-static {}, LX/0AH;->A02()V

    .line 11941
    const/16 v0, 0x64

    .line 11942
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11943
    if-eqz v0, :cond_d

    .line 11944
    move-object v7, v1

    .line 11945
    :cond_d
    iget-boolean v0, v7, LX/06h;->A02:Z

    .line 11946
    if-eqz v0, :cond_11

    .line 11947
    new-instance v10, LX/09k;

    invoke-direct {v10}, LX/09k;-><init>()V

    sput-object v10, LX/09p;->A06:LX/09k;

    goto :goto_8

    .line 11948
    :cond_e
    add-int/lit8 v8, v8, 0x1

    goto :goto_7

    .line 11949
    :goto_8
    :try_start_9
    invoke-static {}, LX/0AH;->A02()V

    .line 11950
    const/16 v0, 0x5d

    .line 11951
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11952
    if-eqz v0, :cond_10

    .line 11953
    sget-object v1, LX/05c;->A01:Ljava/lang/Integer;

    new-instance v0, LX/0Bz;

    invoke-direct {v0, p1, v1}, LX/0Bz;-><init>(Landroid/content/Context;Ljava/lang/Integer;)V

    new-instance v9, Ljava/util/concurrent/FutureTask;

    invoke-direct {v9, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    .line 11954
    sget-object v1, LX/05c;->A0C:Ljava/lang/Integer;

    new-instance v0, LX/0Bz;

    invoke-direct {v0, p1, v1}, LX/0Bz;-><init>(Landroid/content/Context;Ljava/lang/Integer;)V

    new-instance v8, Ljava/util/concurrent/FutureTask;

    invoke-direct {v8, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    .line 11955
    invoke-static {}, LX/0AH;->A02()V

    .line 11956
    const/16 v0, 0x5e

    .line 11957
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 11958
    if-eqz v0, :cond_f

    .line 11959
    new-instance v1, LX/0C0;

    invoke-direct {v1, v9, v8}, LX/0C0;-><init>(Ljava/util/concurrent/FutureTask;Ljava/util/concurrent/FutureTask;)V

    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    .line 11960
    :goto_9
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 11961
    sput-object v9, LX/073;->A03:Ljava/util/concurrent/FutureTask;

    .line 11962
    sput-object v8, LX/073;->A02:Ljava/util/concurrent/FutureTask;

    goto :goto_a

    .line 11963
    :cond_f
    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v9}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 11964
    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v8}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    goto :goto_9

    .line 11965
    :cond_10
    sget-object v1, LX/05c;->A00:Ljava/lang/Integer;

    new-instance v0, LX/0Bz;

    invoke-direct {v0, p1, v1}, LX/0Bz;-><init>(Landroid/content/Context;Ljava/lang/Integer;)V

    .line 11966
    new-instance v1, Ljava/util/concurrent/FutureTask;

    invoke-direct {v1, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    .line 11967
    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    .line 11968
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 11969
    sput-object v1, LX/073;->A01:Ljava/util/concurrent/FutureTask;
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_4

    .line 11970
    :goto_a
    invoke-virtual {v10}, LX/09k;->close()V

    .line 11971
    :cond_11
    sput-object v7, LX/073;->A00:LX/06h;

    .line 11972
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 11973
    sget-object v0, LX/0Ab;->A05:LX/0Ab;

    .line 11974
    const-string v0, "attachBaseContextImpl"

    .line 11975
    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11976
    if-nez v2, :cond_12

    aget-boolean v0, v5, v3

    if-eqz v0, :cond_12

    .line 11977
    const-string v10, "542.0.0.7.103"

    .line 11978
    invoke-virtual {p1}, Landroid/content/Context;->getPackageName()Ljava/lang/String;

    move-result-object v0

    invoke-virtual {p1, v0, v3}, Landroid/content/Context;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;

    move-result-object v9

    const/4 v0, 0x0

    .line 11979
    const-string v1, "prev_startup_app_version"

    invoke-interface {v9, v1, v0}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;

    move-result-object v0

    .line 11980
    const-string v8, "new_processes_since_upgrade"

    invoke-interface {v9, v8, v3}, Landroid/content/SharedPreferences;->getInt(Ljava/lang/String;I)I

    move-result v7

    .line 11981
    invoke-virtual {v10, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_13

    const/4 v0, 0x2

    if-ge v7, v0, :cond_12

    .line 11982
    invoke-interface {v9}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v1

    add-int/lit8 v0, v7, 0x1

    .line 11983
    invoke-interface {v1, v8, v0}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    .line 11984
    :goto_b
    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V

    .line 11985
    :cond_12
    invoke-static {}, LX/0AH;->A02()V

    .line 11986
    invoke-static {p0, v6, v2}, LX/0AH;->A04(Landroid/content/Context;IZ)V

    .line 11987
    new-instance v0, LX/0CG;

    invoke-direct {v0, v3, p0, p0}, LX/0CG;-><init>(ILjava/lang/Object;Ljava/lang/Object;)V

    new-instance v1, Ljava/util/concurrent/FutureTask;

    invoke-direct {v1, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    .line 11988
    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 11989
    sput-object v1, LX/07B;->A00:Ljava/util/concurrent/FutureTask;

    .line 11990
    const-string v0, "FbSoLoaderInit"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 11991
    new-instance v2, LX/09k;

    invoke-direct {v2}, LX/09k;-><init>()V

    sput-object v2, LX/09p;->A08:LX/09k;

    .line 11992
    const v0, 0x20002

    goto :goto_c

    .line 11993
    :cond_13
    invoke-interface {v9}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    .line 11994
    invoke-interface {v0, v1, v10}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    .line 11995
    invoke-interface {v0, v8, v4}, Landroid/content/SharedPreferences$Editor;->putInt(Ljava/lang/String;I)Landroid/content/SharedPreferences$Editor;

    move-result-object v0

    goto :goto_b

    .line 11996
    :goto_c
    :try_start_a
    invoke-static {p0, v0}, LX/09x;->A00(Landroid/content/Context;I)V
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_3

    .line 11997
    invoke-virtual {v2}, LX/09k;->close()V

    .line 11998
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 11999
    :try_start_b
    sget-object v1, LX/098;->A02:Ljava/util/concurrent/ExecutorService;

    .line 12000
    new-instance v0, LX/08u;

    invoke-direct {v0, p0}, LX/08u;-><init>(Landroid/app/Application;)V

    .line 12001
    invoke-interface {v1, v0}, Ljava/util/concurrent/Executor;->execute(Ljava/lang/Runnable;)V

    goto :goto_d
    :try_end_b
    .catch Ljava/lang/Exception; {:try_start_b .. :try_end_b} :catch_2

    :catch_2
    move-exception v1

    .line 12002
    const-string v0, "Failed earlyNativeInit"

    invoke-static {p0, v1, v0}, LX/08g;->A02(Landroid/app/Application;Ljava/lang/Exception;Ljava/lang/String;)V

    .line 12003
    :goto_d
    aget-boolean v0, v5, v3

    if-eqz v0, :cond_14

    .line 12004
    sget-object v0, LX/0AI;->A01:LX/0AI;

    .line 12005
    invoke-static {v0}, LX/0AI;->A00(LX/0AI;)Landroid/content/SharedPreferences;

    move-result-object v1

    const-string v0, "phone_id_synced"

    invoke-interface {v1, v0, v3}, Landroid/content/SharedPreferences;->getBoolean(Ljava/lang/String;Z)Z

    move-result v0

    .line 12006
    if-nez v0, :cond_14

    .line 12007
    invoke-static {}, Lcom/facebook/lite/deviceid/FbLitePhoneIdStore;->A00()Lcom/facebook/lite/deviceid/FbLitePhoneIdStore;

    move-result-object v2

    .line 12008
    new-instance v0, LX/0CG;

    invoke-direct {v0, v4, p0, v2}, LX/0CG;-><init>(ILjava/lang/Object;Ljava/lang/Object;)V

    new-instance v1, Ljava/util/concurrent/FutureTask;

    invoke-direct {v1, v0}, Ljava/util/concurrent/FutureTask;-><init>(Ljava/util/concurrent/Callable;)V

    iput-object v1, v2, Lcom/facebook/lite/deviceid/FbLitePhoneIdStore;->A02:Ljava/util/concurrent/FutureTask;

    .line 12009
    new-instance v0, Ljava/lang/Thread;

    invoke-direct {v0, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V

    .line 12010
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 12011
    :cond_14
    invoke-static {}, LX/0AH;->A02()V

    .line 12012
    const/16 v0, 0x38

    .line 12013
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 12014
    if-eqz v0, :cond_15

    .line 12015
    const-string v0, "DisableClassVerification"

    invoke-static {v0}, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00(Ljava/lang/String;)V

    .line 12016
    new-instance v2, LX/09k;

    invoke-direct {v2}, LX/09k;-><init>()V

    sput-object v2, LX/09p;->A05:LX/09k;

    .line 12017
    :try_start_c
    invoke-static {}, LX/0AH;->A02()V

    .line 12018
    const/16 v0, 0x40

    .line 12019
    invoke-static {p1, v0, v3}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    move-result v0

    .line 12020
    invoke-static {v0}, Lcom/facebook/common/dextricks/verifier/Verifier;->disableRuntimeVerification(Z)V
    :try_end_c
    .catchall {:try_start_c .. :try_end_c} :catchall_3

    .line 12021
    invoke-virtual {v2}, LX/09k;->close()V

    .line 12022
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 12023
    :cond_15
    const-string v0, "ClientApplicationSplittedShell.secondaryDexLoad"

    .line 12024
    invoke-static {v0}, Landroid/os/Trace;->beginSection(Ljava/lang/String;)V

    .line 12025
    :try_start_d
    new-instance v7, LX/09k;

    invoke-direct {v7}, LX/09k;-><init>()V

    sput-object v7, LX/09p;->A04:LX/09k;
    :try_end_d
    .catch Ljava/io/IOException; {:try_start_d .. :try_end_d} :catch_4

    .line 12026
    :try_start_e
    aget-boolean v6, v5, v3

    .line 12027
    new-instance v5, LX/07o;

    invoke-direct {v5, p0}, LX/07o;-><init>(Lcom/facebook/lite/ClientApplicationSplittedShell;)V

    .line 12028
    const-string v2, "SecondaryDexLoader"

    .line 12029
    new-instance v1, LX/0C3;

    invoke-direct {v1, p0}, LX/0C3;-><init>(Landroid/content/Context;)V
    :try_end_e
    .catchall {:try_start_e .. :try_end_e} :catchall_1

    .line 12030
    :try_start_f
    const-string v0, "metadata.txt"

    invoke-virtual {v1, v0}, LX/0C3;->A00(Ljava/lang/String;)Ljava/io/InputStream;

    move-result-object v0

    invoke-virtual {v0}, Ljava/io/InputStream;->close()V
    :try_end_f
    .catch Landroid/content/res/Resources$NotFoundException; {:try_start_f .. :try_end_f} :catch_3
    .catch Ljava/io/IOException; {:try_start_f .. :try_end_f} :catch_3
    .catchall {:try_start_f .. :try_end_f} :catchall_1

    .line 12031
    :try_start_10
    new-instance v0, LX/0C1;

    invoke-direct {v0, p0, v5}, LX/0C1;-><init>(Landroid/content/Context;Ljava/util/concurrent/Executor;)V

    .line 12032
    invoke-virtual {v0, v1, v6}, LX/0C1;->A00(LX/0C3;Z)Z

    move-result v0

    .line 12033
    if-nez v0, :cond_16

    goto :goto_e

    .line 12034
    :catch_3
    move-exception v1

    .line 12035
    const-string v0, "No secondary dex manifest file, trying to start anyway"

    invoke-static {v2, v0, v1}, LX/07R;->A0C(Ljava/lang/String;Ljava/lang/String;Ljava/lang/Throwable;)V

    .line 12036
    :goto_e
    const-string v0, "No main dex store, removing store files"

    invoke-static {v2, v0}, LX/07R;->A08(Ljava/lang/String;Ljava/lang/String;)V

    .line 12037
    invoke-virtual {p0}, Landroid/content/Context;->getApplicationInfo()Landroid/content/pm/ApplicationInfo;

    move-result-object v0

    iget-object v2, v0, Landroid/content/pm/ApplicationInfo;->dataDir:Ljava/lang/String;

    const-string v0, "dex"

    new-instance v1, Ljava/io/File;

    invoke-direct {v1, v2, v0}, Ljava/io/File;-><init>(Ljava/lang/String;Ljava/lang/String;)V

    .line 12038
    sget-object v0, Ljava/util/Collections;->EMPTY_LIST:Ljava/util/List;

    .line 12039
    invoke-static {v1, v0}, LX/0Ba;->A04(Ljava/io/File;Ljava/util/List;)V

    .line 12040
    :cond_16
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 12041
    sget-boolean v0, LX/08H;->A00:Z

    if-eqz v0, :cond_17

    .line 12042
    const-string v1, "MDCDClassLoadInstaller"

    const-string v0, "Tried to install MDCD class logger twice"

    invoke-static {v1, v0}, LX/07R;->A07(Ljava/lang/String;Ljava/lang/String;)V

    .line 12043
    :cond_17
    sput-boolean v4, LX/08H;->A00:Z

    .line 12044
    invoke-static {}, LX/0AH;->A02()V

    const/16 v0, 0x27

    const/4 v2, 0x0

    .line 12045
    invoke-static {p0, v0, v3}, LX/0AH;->A00(Landroid/content/Context;II)I

    move-result v1

    if-lez v1, :cond_18

    .line 12046
    new-instance v0, Ljava/util/Random;

    invoke-direct {v0}, Ljava/util/Random;-><init>()V

    invoke-virtual {v0, v1}, Ljava/util/Random;->nextInt(I)I

    move-result v0

    if-nez v0, :cond_18

    const/4 v2, 0x1

    .line 12047
    :cond_18
    sput-boolean v2, LX/08H;->A01:Z

    if-eqz v2, :cond_19

    .line 12048
    invoke-static {p0}, LX/08P;->A00(Landroid/content/Context;)LX/08P;

    move-result-object v0

    new-instance v1, LX/08p;

    invoke-direct {v1}, LX/08p;-><init>()V

    .line 12049
    iget-object v0, v0, LX/08P;->A04:Ljava/util/concurrent/ConcurrentLinkedQueue;

    invoke-virtual {v0, v1}, Ljava/util/AbstractCollection;->add(Ljava/lang/Object;)Z
    :try_end_10
    .catchall {:try_start_10 .. :try_end_10} :catchall_1

    .line 12050
    :cond_19
    :try_start_11
    invoke-virtual {v7}, LX/09k;->close()V
    :try_end_11
    .catch Ljava/io/IOException; {:try_start_11 .. :try_end_11} :catch_4

    .line 12051
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 12052
    invoke-static {}, Landroid/os/Trace;->endSection()V

    .line 12053
    return-void

    .line 12054
    :catchall_1
    move-exception v1

    .line 12055
    :try_start_12
    invoke-virtual {v7}, LX/09k;->close()V

    goto :goto_f
    :try_end_12
    .catchall {:try_start_12 .. :try_end_12} :catchall_2

    :catchall_2
    move-exception v0

    :try_start_13
    invoke-static {v1, v0}, LX/05a;->A00(Ljava/lang/Throwable;Ljava/lang/Throwable;)V

    :goto_f
    throw v1
    :try_end_13
    .catch Ljava/io/IOException; {:try_start_13 .. :try_end_13} :catch_4

    :catch_4
    move-exception v1

    .line 12056
    new-instance v0, Ljava/lang/RuntimeException;

    invoke-direct {v0, v1}, Ljava/lang/RuntimeException;-><init>(Ljava/lang/Throwable;)V

    throw v0

    .line 12057
    :catchall_3
    move-exception v1

    .line 12058
    :try_start_14
    invoke-virtual {v2}, LX/09k;->close()V
    :try_end_14
    .catchall {:try_start_14 .. :try_end_14} :catchall_6

    throw v1

    .line 12059
    :cond_1a
    new-instance v0, Ljava/lang/UnsupportedOperationException;

    invoke-direct {v0}, Ljava/lang/UnsupportedOperationException;-><init>()V

    throw v0

    .line 12060
    :catchall_4
    move-exception v1

    .line 12061
    :try_start_15
    invoke-virtual {v10}, LX/09k;->close()V
    :try_end_15
    .catchall {:try_start_15 .. :try_end_15} :catchall_6

    throw v1

    .line 12062
    :cond_1b
    const-string v0, "LeanAndroidSharedPrefsProvider was already initialized"

    .line 12063
    invoke-static {v0}, LX/000;->A02(Ljava/lang/String;)Ljava/lang/IllegalStateException;

    move-result-object v0

    .line 12064
    throw v0

    .line 12065
    :cond_1c
    const-string v0, "LeanMockConnectivityProvider was already initialized"

    .line 12066
    invoke-static {v0}, LX/000;->A02(Ljava/lang/String;)Ljava/lang/IllegalStateException;

    move-result-object v0

    .line 12067
    throw v0

    .line 12068
    :catchall_5
    move-exception v1

    .line 12069
    :try_start_16
    invoke-virtual {v8}, LX/09k;->close()V
    :try_end_16
    .catchall {:try_start_16 .. :try_end_16} :catchall_6

    throw v1

    .line 12070
    :catchall_6
    move-exception v0

    invoke-static {v1, v0}, LX/05a;->A00(Ljava/lang/Throwable;Ljava/lang/Throwable;)V

    throw v1
.end method

.method public final getCacheDir()Ljava/io/File;
    .locals 2

    .line 0
    invoke-super {p0}, Landroid/content/ContextWrapper;->getCacheDir()Ljava/io/File;

    .line 1
    .line 2
    .line 3
    move-result-object v1

    .line 4
    const/4 v0, 0x1

    .line 5
    invoke-static {v1, v0}, LX/05j;->A06(Ljava/lang/Object;I)V

    .line 6
    .line 7
    .line 8
    return-object v1
    .line 9
    .line 10
    .line 11
    .line 12
    .line 13
    .line 14
    .line 15
    .line 16
    .line 17
    .line 18
    .line 19
    .line 20
    .line 21
    .line 22
    .line 23
    .line 24
    .line 25
    .line 26
.end method

.method public final getDir(Ljava/lang/String;I)Ljava/io/File;
    .locals 1

    .line 0
    const/4 v0, 0x1

    .line 1
    invoke-static {p1, v0}, LX/05j;->A06(Ljava/lang/Object;I)V

    .line 2
    .line 3
    .line 4
    invoke-super {p0, p1, p2}, Landroid/content/ContextWrapper;->getDir(Ljava/lang/String;I)Ljava/io/File;

    .line 5
    .line 6
    .line 7
    move-result-object v0

    .line 8
    return-object v0
    .line 9
    .line 10
    .line 11
    .line 12
    .line 13
    .line 14
    .line 15
    .line 16
    .line 17
.end method

.method public final onCreate()V
    .locals 5

    .line 0
    invoke-super {p0}, Landroid/app/Application;->onCreate()V

    .line 1
    .line 2
    .line 3
    invoke-static {}, LX/0AH;->A02()V

    .line 4
    .line 5
    .line 6
    const/16 v0, 0x50

    .line 7
    .line 8
    const/4 v2, 0x0

    .line 9
    invoke-static {p0, v0, v2}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    .line 10
    .line 11
    .line 12
    move-result v0

    .line 13
    if-eqz v0, :cond_0

    .line 14
    .line 15
    iget-object v0, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00:[Z

    .line 16
    .line 17
    aget-boolean v0, v0, v2

    .line 18
    .line 19
    invoke-static {v0}, LX/00O;->A02(Z)V

    .line 20
    .line 21
    .line 22
    :cond_0
    invoke-static {}, LX/0AH;->A02()V

    .line 23
    .line 24
    .line 25
    const/16 v0, 0x69

    .line 26
    .line 27
    invoke-static {p0, v0, v2}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    .line 28
    .line 29
    .line 30
    move-result v0

    .line 31
    if-eqz v0, :cond_1

    .line 32
    .line 33
    invoke-static {p0}, Lcom/facebook/perf/background/BackgroundStartupDetector;->installFromApplicationOnCreate(Landroid/app/Application;)Lcom/facebook/perf/background/BackgroundStartupDetector;

    .line 34
    .line 35
    .line 36
    :cond_1
    sget v1, Landroid/os/Build$VERSION;->SDK_INT:I

    .line 37
    .line 38
    const/16 v0, 0x23

    .line 39
    .line 40
    if-lt v1, v0, :cond_2

    .line 41
    .line 42
    iget-object v0, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A00:[Z

    .line 43
    .line 44
    aget-boolean v0, v0, v2

    .line 45
    .line 46
    if-eqz v0, :cond_2

    .line 47
    .line 48
    invoke-static {}, LX/0AH;->A02()V

    .line 49
    .line 50
    .line 51
    const/16 v0, 0x55

    .line 52
    .line 53
    invoke-static {p0, v0, v2}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    .line 54
    .line 55
    .line 56
    move-result v0

    .line 57
    if-eqz v0, :cond_2

    .line 58
    .line 59
    new-instance v0, Lcom/facebook/lite/splitdex/reliability/FixEdgeToEdgeOnRecreate$1;

    .line 60
    .line 61
    invoke-direct {v0}, Lcom/facebook/lite/splitdex/reliability/FixEdgeToEdgeOnRecreate$1;-><init>()V

    .line 62
    .line 63
    .line 64
    invoke-virtual {p0, v0}, Landroid/app/Application;->registerActivityLifecycleCallbacks(Landroid/app/Application$ActivityLifecycleCallbacks;)V

    .line 65
    .line 66
    .line 67
    :cond_2
    sget-object v4, LX/0Ab;->A05:LX/0Ab;

    .line 68
    .line 69
    new-instance v3, LX/00Q;

    .line 70
    .line 71
    invoke-direct {v3, p0}, LX/00Q;-><init>(Lcom/facebook/lite/ClientApplicationSplittedShell;)V

    .line 72
    .line 73
    .line 74
    iget-boolean v0, v4, LX/0Ab;->A03:Z

    .line 75
    .line 76
    if-eqz v0, :cond_3

    .line 77
    .line 78
    iget-object v0, v4, LX/0Ab;->A04:Landroid/os/ConditionVariable;

    .line 79
    .line 80
    invoke-virtual {v0}, Landroid/os/ConditionVariable;->close()V

    .line 81
    .line 82
    .line 83
    invoke-static {v2}, Landroid/os/Process;->getThreadPriority(I)I

    .line 84
    .line 85
    .line 86
    move-result v2

    .line 87
    iget v0, v4, LX/0Ab;->A00:I

    .line 88
    .line 89
    sub-int v1, v2, v0

    .line 90
    .line 91
    const/16 v0, -0x14

    .line 92
    .line 93
    invoke-static {v1, v0}, Ljava/lang/Math;->max(II)I

    .line 94
    .line 95
    .line 96
    move-result v1

    .line 97
    new-instance v0, LX/00R;

    .line 98
    .line 99
    invoke-direct {v0, v3, v1, v2}, LX/00R;-><init>(Ljava/lang/Runnable;II)V

    .line 100
    .line 101
    .line 102
    new-instance v2, LX/0Ac;

    .line 103
    .line 104
    invoke-direct {v2, v4, v0}, LX/0Ac;-><init>(LX/0Ab;Ljava/lang/Runnable;)V

    .line 105
    .line 106
    .line 107
    const-string v1, "AppCreate"

    .line 108
    .line 109
    new-instance v0, Ljava/lang/Thread;

    .line 110
    .line 111
    invoke-direct {v0, v2, v1}, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;Ljava/lang/String;)V

    .line 112
    .line 113
    .line 114
    invoke-virtual {v0}, Ljava/lang/Thread;->start()V

    .line 115
    .line 116
    .line 117
    return-void

    .line 118
    :cond_3
    invoke-virtual {v3}, LX/00Q;->run()V

    .line 119
    .line 120
    .line 121
    return-void
    .line 122
    .line 123
    .line 124
    .line 125
    .line 126
    .line 127
    .line 128
    .line 129
    .line 130
    .line 131
    .line 132
    .line 133
    .line 134
    .line 135
    .line 136
    .line 137
    .line 138
    .line 139
.end method

.method public final onTrimMemory(I)V
    .locals 3

    .line 0
    invoke-super {p0, p1}, Landroid/app/Application;->onTrimMemory(I)V

    .line 1
    .line 2
    .line 3
    sget-object v1, LX/0Ab;->A05:LX/0Ab;

    .line 4
    .line 5
    iget-boolean v0, v1, LX/0Ab;->A03:Z

    .line 6
    .line 7
    if-eqz v0, :cond_0

    .line 8
    .line 9
    iget-object v2, v1, LX/0Ab;->A04:Landroid/os/ConditionVariable;

    .line 10
    .line 11
    const-wide/16 v0, 0x0

    .line 12
    .line 13
    invoke-virtual {v2, v0, v1}, Landroid/os/ConditionVariable;->block(J)Z

    .line 14
    .line 15
    .line 16
    :cond_0
    iget-object v0, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A01:LX/00S;

    .line 17
    .line 18
    if-eqz v0, :cond_1

    .line 19
    .line 20
    iget-object v0, p0, Lcom/facebook/lite/ClientApplicationSplittedShell;->A01:LX/00S;

    .line 21
    .line 22
    invoke-interface {v0, p1}, LX/00S;->onTrimMemory(I)V

    .line 23
    .line 24
    .line 25
    :cond_1
    return-void
    .line 26
    .line 27
    .line 28
    .line 29
    .line 30
    .line 31
    .line 32
    .line 33
    .line 34
    .line 35
    .line 36
    .line 37
    .line 38
    .line 39
    .line 40
    .line 41
    .line 42
.end method
