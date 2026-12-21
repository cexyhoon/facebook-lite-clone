.class public final LX/0C1;
.super Ljava/lang/Object;
.source ""


# instance fields
.field public final A00:Landroid/content/Context;

.field public final A01:Ljava/io/File;

.field public final A02:Ljava/util/concurrent/Executor;


# direct methods
.method public constructor <init>(Landroid/content/Context;Ljava/util/concurrent/Executor;)V
    .locals 3

    .line 0
    invoke-virtual {p1}, Landroid/content/Context;->getApplicationInfo()Landroid/content/pm/ApplicationInfo;

    .line 1
    .line 2
    .line 3
    move-result-object v0

    .line 4
    iget-object v2, v0, Landroid/content/pm/ApplicationInfo;->dataDir:Ljava/lang/String;

    .line 5
    .line 6
    const-string v1, "dex"

    .line 7
    .line 8
    new-instance v0, Ljava/io/File;

    .line 9
    .line 10
    invoke-direct {v0, v2, v1}, Ljava/io/File;-><init>(Ljava/lang/String;Ljava/lang/String;)V

    .line 11
    .line 12
    .line 13
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    .line 14
    .line 15
    .line 16
    iput-object p1, p0, LX/0C1;->A00:Landroid/content/Context;

    .line 17
    .line 18
    iput-object v0, p0, LX/0C1;->A01:Ljava/io/File;

    .line 19
    .line 20
    iput-object p2, p0, LX/0C1;->A02:Ljava/util/concurrent/Executor;

    .line 21
    .line 22
    return-void
    .line 23
    .line 24
    .line 25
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
    .line 43
    .line 44
    .line 45
    .line 46
    .line 47
    .line 48
    .line 49
    .line 50
    .line 51
    .line 52
    .line 53
    .line 54
    .line 55
    .line 56
    .line 57
    .line 58
    .line 59
    .line 60
    .line 61
    .line 62
.end method


# virtual methods
.method public final A00(LX/0C3;Z)Z
    .locals 17

    .line 0
    const-string v9, "DexStore"

    .line 1
    .line 2
    move-object/from16 v5, p0

    .line 3
    .line 4
    iget-object v6, v5, LX/0C1;->A01:Ljava/io/File;

    .line 5
    .line 6
    invoke-virtual {v6}, Ljava/io/File;->mkdirs()Z

    .line 7
    .line 8
    .line 9
    move-result v0

    .line 10
    if-nez v0, :cond_1

    .line 11
    .line 12
    invoke-virtual {v6}, Ljava/io/File;->isDirectory()Z

    .line 13
    .line 14
    .line 15
    move-result v0

    .line 16
    if-nez v0, :cond_1

    .line 17
    .line 18
    const-string v0, "cannot mkdir: "

    .line 19
    .line 20
    invoke-static {v0, v6}, LX/000;->A04(Ljava/lang/String;Ljava/lang/Object;)Ljava/lang/String;

    .line 21
    .line 22
    .line 23
    move-result-object v0

    .line 24
    new-instance v2, Ljava/io/IOException;

    .line 25
    .line 26
    invoke-direct {v2, v0}, Ljava/io/IOException;-><init>(Ljava/lang/String;)V

    .line 27
    .line 28
    .line 29
    :cond_0
    throw v2

    .line 30
    :cond_1
    invoke-static {}, LX/000;->A0E()Ljava/util/ArrayList;

    .line 31
    .line 32
    .line 33
    move-result-object v12

    .line 34
    const-string v0, "metadata.txt"

    .line 35
    .line 36
    move-object/from16 v3, p1

    .line 37
    .line 38
    invoke-virtual {v3, v0}, LX/0C3;->A00(Ljava/lang/String;)Ljava/io/InputStream;

    .line 39
    .line 40
    .line 41
    move-result-object v8

    .line 42
    const/4 v11, 0x0

    .line 43
    :try_start_0
    const-string v1, "UTF-8"

    .line 44
    .line 45
    new-instance v0, Ljava/io/InputStreamReader;

    .line 46
    .line 47
    invoke-direct {v0, v8, v1}, Ljava/io/InputStreamReader;-><init>(Ljava/io/InputStream;Ljava/lang/String;)V

    .line 48
    .line 49
    .line 50
    new-instance v7, Ljava/io/BufferedReader;

    .line 51
    .line 52
    invoke-direct {v7, v0}, Ljava/io/BufferedReader;-><init>(Ljava/io/Reader;)V
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :catchall_1

    .line 53
    .line 54
    .line 55
    const-string v10, "dex"

    .line 56
    .line 57
    const/4 v4, 0x0

    .line 58
    const/16 v16, 0x0

    .line 59
    .line 60
    :goto_0
    :try_start_1
    invoke-virtual {v7}, Ljava/io/BufferedReader;->readLine()Ljava/lang/String;

    .line 61
    .line 62
    .line 63
    move-result-object v13

    .line 64
    if-eqz v13, :cond_b

    .line 65
    .line 66
    const-string v0, "."

    .line 67
    .line 68
    invoke-virtual {v13, v0}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z

    .line 69
    .line 70
    .line 71
    move-result v0
    :try_end_1
    .catchall {:try_start_1 .. :try_end_1} :catchall_0

    .line 72
    const-string v1, "Illegal line in manifest file: "

    .line 73
    .line 74
    const-string v2, " "

    .line 75
    .line 76
    const/4 v14, 0x1

    .line 77
    if-eqz v0, :cond_4

    .line 78
    .line 79
    :try_start_2
    const-string v0, "superpack_extension"

    .line 80
    .line 81
    invoke-virtual {v13, v0, v14}, Ljava/lang/String;->startsWith(Ljava/lang/String;I)Z

    .line 82
    .line 83
    .line 84
    move-result v0

    .line 85
    if-eqz v0, :cond_2

    .line 86
    .line 87
    invoke-virtual {v13}, Ljava/lang/String;->length()I

    .line 88
    .line 89
    .line 90
    move-result v2

    .line 91
    const/16 v0, 0x15

    .line 92
    .line 93
    if-ge v0, v2, :cond_a

    .line 94
    .line 95
    invoke-virtual {v13, v0}, Ljava/lang/String;->substring(I)Ljava/lang/String;

    .line 96
    .line 97
    .line 98
    move-result-object v11

    .line 99
    goto :goto_0

    .line 100
    :cond_2
    const-string v0, "id"

    .line 101
    .line 102
    invoke-virtual {v13, v0, v14}, Ljava/lang/String;->startsWith(Ljava/lang/String;I)Z

    .line 103
    .line 104
    .line 105
    move-result v0

    .line 106
    if-eqz v0, :cond_3

    .line 107
    .line 108
    invoke-virtual {v13, v2}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    .line 109
    .line 110
    .line 111
    move-result-object v0

    .line 112
    aget-object v10, v0, v14

    .line 113
    .line 114
    goto :goto_0

    .line 115
    :cond_3
    const-string v2, "DexStoreUtils"

    .line 116
    .line 117
    const-string v1, "Ignoring dex metadata pragma: %s"

    .line 118
    .line 119
    filled-new-array {v13}, [Ljava/lang/Object;

    .line 120
    .line 121
    .line 122
    move-result-object v0

    .line 123
    invoke-static {v2, v1, v0}, LX/07R;->A0K(Ljava/lang/String;Ljava/lang/String;[Ljava/lang/Object;)V

    .line 124
    .line 125
    .line 126
    goto :goto_0

    .line 127
    :cond_4
    invoke-virtual {v13, v2}, Ljava/lang/String;->split(Ljava/lang/String;)[Ljava/lang/String;

    .line 128
    .line 129
    .line 130
    move-result-object v2

    .line 131
    array-length v15, v2

    .line 132
    const/4 v0, 0x3

    .line 133
    if-ne v15, v0, :cond_9

    .line 134
    .line 135
    aget-object v1, v2, v4

    .line 136
    .line 137
    aget-object v0, v2, v14

    .line 138
    .line 139
    new-instance v2, LX/0Br;

    .line 140
    .line 141
    invoke-direct {v2, v1, v0, v11}, LX/0Br;-><init>(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)V

    .line 142
    .line 143
    .line 144
    iget-object v1, v2, LX/0Br;->A00:Ljava/lang/String;

    .line 145
    .line 146
    const-string v0, ".dex"

    .line 147
    .line 148
    invoke-virtual {v1, v0}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z

    .line 149
    .line 150
    .line 151
    move-result v0

    .line 152
    if-eqz v0, :cond_6

    .line 153
    .line 154
    iget-object v0, v2, LX/0Br;->A02:Ljava/lang/String;

    .line 155
    .line 156
    if-nez v0, :cond_6

    .line 157
    .line 158
    :cond_5
    :goto_1
    invoke-virtual {v12, v2}, Ljava/util/AbstractCollection;->add(Ljava/lang/Object;)Z

    .line 159
    .line 160
    .line 161
    goto :goto_0

    .line 162
    :cond_6
    const-string v0, ".jar"

    .line 163
    .line 164
    invoke-virtual {v1, v0}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z

    .line 165
    .line 166
    .line 167
    move-result v0

    .line 168
    if-eqz v0, :cond_7

    .line 169
    .line 170
    iget-object v0, v2, LX/0Br;->A02:Ljava/lang/String;

    .line 171
    .line 172
    if-nez v0, :cond_7

    .line 173
    .line 174
    goto :goto_1

    .line 175
    :cond_7
    const-string v1, "spo"

    .line 176
    .line 177
    iget-object v0, v2, LX/0Br;->A02:Ljava/lang/String;

    .line 178
    .line 179
    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    .line 180
    .line 181
    .line 182
    move-result v0

    .line 183
    if-nez v0, :cond_5

    .line 184
    .line 185
    if-nez v16, :cond_8

    .line 186
    .line 187
    const/16 v16, 0x1

    .line 188
    .line 189
    goto :goto_1

    .line 190
    :cond_8
    const-string v0, "More than one compressed dex isn\'t supported!"

    .line 191
    .line 192
    new-instance v1, LX/0Bm;

    .line 193
    .line 194
    invoke-direct {v1, v0}, Ljava/lang/RuntimeException;-><init>(Ljava/lang/String;)V

    .line 195
    .line 196
    .line 197
    goto :goto_2

    .line 198
    :cond_9
    invoke-static {}, LX/000;->A08()Ljava/lang/StringBuilder;

    .line 199
    .line 200
    .line 201
    move-result-object v0

    .line 202
    invoke-static {v1, v13, v0}, LX/000;->A06(Ljava/lang/String;Ljava/lang/String;Ljava/lang/StringBuilder;)Ljava/lang/String;

    .line 203
    .line 204
    .line 205
    move-result-object v0

    .line 206
    new-instance v1, LX/0Bm;

    .line 207
    .line 208
    invoke-direct {v1, v0}, Ljava/lang/RuntimeException;-><init>(Ljava/lang/String;)V

    .line 209
    .line 210
    .line 211
    goto :goto_2

    .line 212
    :cond_a
    invoke-static {}, LX/000;->A08()Ljava/lang/StringBuilder;

    .line 213
    .line 214
    .line 215
    move-result-object v0

    .line 216
    invoke-static {v1, v13, v0}, LX/000;->A06(Ljava/lang/String;Ljava/lang/String;Ljava/lang/StringBuilder;)Ljava/lang/String;

    .line 217
    .line 218
    .line 219
    move-result-object v0

    .line 220
    new-instance v1, LX/0Bm;

    .line 221
    .line 222
    invoke-direct {v1, v0}, Ljava/lang/RuntimeException;-><init>(Ljava/lang/String;)V

    .line 223
    .line 224
    .line 225
    :goto_2
    throw v1
    :try_end_2
    .catchall {:try_start_2 .. :try_end_2} :catchall_0

    .line 226
    :catchall_0
    move-exception v2

    .line 227
    move-object v11, v7

    .line 228
    goto :goto_3

    .line 229
    :catchall_1
    move-exception v2

    .line 230
    :goto_3
    invoke-static {v8}, LX/0BS;->A00(Ljava/io/Closeable;)V

    .line 231
    .line 232
    .line 233
    if-eqz v11, :cond_0

    .line 234
    .line 235
    invoke-static {v11}, LX/0BS;->A00(Ljava/io/Closeable;)V

    .line 236
    .line 237
    .line 238
    throw v2

    .line 239
    :cond_b
    invoke-static {v8}, LX/0BS;->A00(Ljava/io/Closeable;)V

    .line 240
    .line 241
    .line 242
    invoke-static {v7}, LX/0BS;->A00(Ljava/io/Closeable;)V

    .line 243
    .line 244
    .line 245
    new-instance v2, LX/0Bo;

    .line 246
    .line 247
    invoke-direct {v2, v12, v11, v10}, LX/0Bo;-><init>(Ljava/util/List;Ljava/lang/String;Ljava/lang/String;)V

    .line 248
    .line 249
    .line 250
    iget-object v0, v2, LX/0Bo;->A02:Ljava/util/List;

    .line 251
    .line 252
    invoke-interface {v0}, Ljava/util/List;->isEmpty()Z

    .line 253
    .line 254
    .line 255
    move-result v0

    .line 256
    if-eqz v0, :cond_c

    .line 257
    .line 258
    const-string v0, "No secondary dex file, trying to start anyway"

    .line 259
    .line 260
    invoke-static {v9, v0}, LX/07R;->A08(Ljava/lang/String;Ljava/lang/String;)V

    .line 261
    .line 262
    .line 263
    const/4 v0, 0x0

    .line 264
    return v0

    .line 265
    :cond_c
    sget v1, Landroid/os/Build$VERSION;->SDK_INT:I

    .line 266
    .line 267
    const/16 v0, 0x1d

    .line 268
    .line 269
    if-lt v1, v0, :cond_e

    .line 270
    .line 271
    const/16 v0, 0x21

    .line 272
    .line 273
    if-le v1, v0, :cond_d

    .line 274
    .line 275
    invoke-static {}, LX/0AH;->A02()V

    .line 276
    .line 277
    .line 278
    iget-object v0, v5, LX/0C1;->A00:Landroid/content/Context;

    .line 279
    .line 280
    invoke-virtual {v0}, Landroid/content/Context;->getApplicationContext()Landroid/content/Context;

    .line 281
    .line 282
    .line 283
    move-result-object v1

    .line 284
    const/16 v0, 0x47

    .line 285
    .line 286
    invoke-static {v1, v0, v4}, LX/0AH;->A05(Landroid/content/Context;IZ)Z

    .line 287
    .line 288
    .line 289
    move-result v0

    .line 290
    if-eqz v0, :cond_e

    .line 291
    .line 292
    :cond_d
    iget-object v0, v5, LX/0C1;->A00:Landroid/content/Context;

    .line 293
    .line 294
    new-instance v4, LX/0B1;

    .line 295
    .line 296
    invoke-direct {v4, v0, v3, v2, v6}, LX/0B1;-><init>(Landroid/content/Context;LX/0C3;LX/0Bo;Ljava/io/File;)V

    .line 297
    .line 298
    .line 299
    :goto_4
    const-string v3, "dex_lock"

    .line 300
    .line 301
    invoke-static {v6, v3}, LX/000;->A01(Ljava/io/File;Ljava/lang/String;)Ljava/io/File;

    .line 302
    .line 303
    .line 304
    move-result-object v2

    .line 305
    goto :goto_5

    .line 306
    :cond_e
    new-instance v4, LX/0Ap;

    .line 307
    .line 308
    invoke-direct {v4, v3, v2, v6}, LX/0Ap;-><init>(LX/0C3;LX/0Bo;Ljava/io/File;)V

    .line 309
    .line 310
    .line 311
    goto :goto_4

    .line 312
    :goto_5
    :try_start_3
    const/4 v1, 0x0

    .line 313
    new-instance v0, LX/0Aw;

    .line 314
    .line 315
    invoke-direct {v0, v2, v1}, LX/0Aw;-><init>(Ljava/io/File;Ljava/lang/Runnable;)V
    :try_end_3
    .catchall {:try_start_3 .. :try_end_3} :catchall_7

    .line 316
    .line 317
    .line 318
    :try_start_4
    invoke-interface {v4}, LX/0C2;->A6x()V
    :try_end_4
    .catchall {:try_start_4 .. :try_end_4} :catchall_5

    .line 319
    .line 320
    .line 321
    :try_start_5
    invoke-virtual {v0}, LX/0Aw;->close()V
    :try_end_5
    .catchall {:try_start_5 .. :try_end_5} :catchall_7

    .line 322
    .line 323
    .line 324
    :try_start_6
    invoke-static {v6, v3}, LX/000;->A01(Ljava/io/File;Ljava/lang/String;)Ljava/io/File;

    .line 325
    .line 326
    .line 327
    move-result-object v0

    .line 328
    new-instance v2, LX/0Aw;

    .line 329
    .line 330
    invoke-direct {v2, v0, v1}, LX/0Aw;-><init>(Ljava/io/File;Ljava/lang/Runnable;)V
    :try_end_6
    .catchall {:try_start_6 .. :try_end_6} :catchall_4

    .line 331
    .line 332
    .line 333
    :try_start_7
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    .line 334
    .line 335
    .line 336
    move-result-wide v0

    .line 337
    sput-wide v0, LX/0AC;->A02:J

    .line 338
    .line 339
    iget-object v1, v5, LX/0C1;->A00:Landroid/content/Context;

    .line 340
    .line 341
    iget-object v0, v5, LX/0C1;->A02:Ljava/util/concurrent/Executor;

    .line 342
    .line 343
    move/from16 v3, p2

    .line 344
    .line 345
    invoke-interface {v4, v1, v0, v3}, LX/0C2;->ARW(Landroid/content/Context;Ljava/util/concurrent/Executor;Z)V
    :try_end_7
    .catchall {:try_start_7 .. :try_end_7} :catchall_2

    .line 346
    .line 347
    .line 348
    :try_start_8
    invoke-virtual {v2}, LX/0Aw;->close()V
    :try_end_8
    .catchall {:try_start_8 .. :try_end_8} :catchall_4

    .line 349
    .line 350
    .line 351
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    .line 352
    .line 353
    .line 354
    move-result-wide v0

    .line 355
    sput-wide v0, LX/0AC;->A01:J

    .line 356
    .line 357
    const/4 v0, 0x1

    .line 358
    return v0

    .line 359
    :catchall_2
    move-exception v1

    .line 360
    :try_start_9
    invoke-virtual {v2}, LX/0Aw;->close()V

    .line 361
    .line 362
    .line 363
    goto :goto_6
    :try_end_9
    .catchall {:try_start_9 .. :try_end_9} :catchall_3

    .line 364
    :catchall_3
    move-exception v0

    .line 365
    :try_start_a
    invoke-static {v1, v0}, LX/05a;->A00(Ljava/lang/Throwable;Ljava/lang/Throwable;)V

    .line 366
    .line 367
    .line 368
    :goto_6
    throw v1
    :try_end_a
    .catchall {:try_start_a .. :try_end_a} :catchall_4

    .line 369
    :catchall_4
    move-exception v2

    .line 370
    invoke-static {}, Ljava/lang/System;->nanoTime()J

    .line 371
    .line 372
    .line 373
    move-result-wide v0

    .line 374
    sput-wide v0, LX/0AC;->A01:J

    .line 375
    .line 376
    throw v2

    .line 377
    :catchall_5
    move-exception v1

    .line 378
    :try_start_b
    invoke-virtual {v0}, LX/0Aw;->close()V

    .line 379
    .line 380
    .line 381
    goto :goto_7
    :try_end_b
    .catchall {:try_start_b .. :try_end_b} :catchall_6

    .line 382
    :catchall_6
    move-exception v0

    .line 383
    :try_start_c
    invoke-static {v1, v0}, LX/05a;->A00(Ljava/lang/Throwable;Ljava/lang/Throwable;)V

    .line 384
    .line 385
    .line 386
    :goto_7
    throw v1
    :try_end_c
    .catchall {:try_start_c .. :try_end_c} :catchall_7

    .line 387
    :catchall_7
    move-exception v2

    .line 388
    throw v2
    .line 389
    .line 390
    .line 391
    .line 392
    .line 393
    .line 394
    .line 395
    .line 396
    .line 397
    .line 398
    .line 399
    .line 400
    .line 401
    .line 402
    .line 403
.end method
