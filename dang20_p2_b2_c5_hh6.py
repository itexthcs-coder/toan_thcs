import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def bt_dang20_p2_b2_c5_hh6(self):
    # Dạng 20: Bài toán thực tế chia đôi khu vườn hình bình hành bằng lối đi qua tâm đối xứng O (TikZ)
    a = random.choice([16, 18, 20, 24])
    h = random.choice([10, 12, 14])
    x = random.choice([4, 5, 6])
    d = random.choice([6, 7, 8])
    area_all = a * h
    area_half = area_all // 2
    df_len = a - x
    ef_len = 2 * d

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (5.6,2.2);\n'
        '\\coordinate (A) at (1.2,2.2);\n'
        '\\coordinate (O) at (2.8,1.1);\n'
        '\\coordinate (E) at (2.4,2.2);\n'
        '\\coordinate (F) at (3.2,0);\n'
        '\\fill[black!12] (A)--(E)--(F)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
        '\\draw[line width=1.4pt] (E)--(F);\n'
        '\\fill (O) circle (1.3pt) node[left=3pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\fill (F) circle (1pt) node[below] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Bác Hùng có một khu vườn hình bình hành $ABCD$ có cạnh $AB = %s\\text{ m}$, chiều cao ứng với cạnh $AB$ là $%s\\text{ m}$ và tâm đối xứng $O$ là giao điểm hai đường chéo. Bác làm một lối đi thẳng $EF$ đi qua tâm $O$, cắt cạnh $AB$ tại $E$ (với $AE = %s\\text{ m}$, $OE = %s\\text{ m}$) và cắt cạnh $CD$ tại $F$ để chia khu vườn thành hai phần $AEFD$ và $CBEF$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, h, x, d, tikz)
    )

    l1 = [
        ('\\True Hai điểm $E$ và $F$ đối xứng nhau qua tâm $O$ nên $CF = %s\\text{ m}$ và độ dài lối đi $EF = %s\\text{ m}$' % (x, ef_len),
         'Đúng. Khi quay khu vườn một nửa vòng quanh tâm $O$, cạnh $AB$ biến thành cạnh $CD$ và đường thẳng $EF$ biến thành chính nó, nên $E$ biến thành $F$. Do đó $O$ là trung điểm $EF$ ($EF = 2 \\cdot %s = %s\\text{ m}$) và $CF = AE = %s\\text{ m}$.' % (d, ef_len, x)),
        ('Độ dài đoạn $CF = %s\\text{ m}$ và độ dài lối đi $EF = %s\\text{ m}$' % (df_len, ef_len),
         'Sai. Qua phép đối xứng tâm $O$, $A$ ứng với $C$ và $E$ ứng với $F$, nên $CF = AE = %s\\text{ m}$ (còn $DF = BE = %s\\text{ m}$).' % (x, df_len))
    ]
    l2 = [
        ('\\True Khi quay cả khu vườn nửa vòng quanh $O$, hai phần đất $AEFD$ và $CBEF$ chồng khít lên nhau nên có diện tích bằng nhau',
         'Đúng. Phép quay nửa vòng quanh tâm $O$ biến $A \\leftrightarrow C$, $D \\leftrightarrow B$ và $E \\leftrightarrow F$, tức biến phần đất $AEFD$ thành đúng phần đất $CBEF$ nên hai phần có diện tích bằng nhau.'),
        ('Phần đất $AEFD$ có diện tích nhỏ hơn phần đất $CBEF$ vì $AE < BE$',
         'Sai. Phần $AEFD$ có đáy nhỏ $AE = %s\\text{ m}$ nhưng đáy lớn $DF = %s\\text{ m}$, còn phần $CBEF$ có đáy nhỏ $CF = %s\\text{ m}$ và đáy lớn $BE = %s\\text{ m}$, nên hai hình thang hoàn toàn bằng nhau.' % (x, df_len, x, df_len))
    ]
    l3 = [
        ('\\True Diện tích của mỗi phần đất trồng trọt ($AEFD$ và $CBEF$) đều bằng $%s\\text{ m}^2$' % (area_half),
         'Đúng. Diện tích cả khu vườn là $%s \\cdot %s = %s\\text{ m}^2$. Do lối đi qua tâm $O$ chia đôi khu vườn nên mỗi phần có diện tích $\\dfrac{%s}{2} = %s\\text{ m}^2$.' % (a, h, area_all, area_all, area_half)),
        ('Diện tích của phần đất $AEFD$ bằng $%s\\text{ m}^2$' % (area_all),
         'Sai. $%s\\text{ m}^2$ là diện tích của cả khu vườn hình bình hành $ABCD$, còn mỗi nửa có diện tích $\\dfrac{%s}{2} = %s\\text{ m}^2$.' % (area_all, area_all, area_half))
    ]
    l4 = [
        ('\\True Tổng độ dài hai cạnh $AE + DF$ bằng độ dài cạnh $AB = %s\\text{ m}$' % (a),
         'Đúng. Vì $DF = BE$ nên $AE + DF = AE + BE = AB = %s\\text{ m}$.' % (a)),
        ('Độ dài đoạn $DF$ bằng $%s\\text{ m}$ và bằng đoạn $AE$' % (x),
         'Sai. Ta có $CF = AE = %s\\text{ m}$ nên $DF = CD - CF = %s - %s = %s\\text{ m}$.' % (x, a, x, df_len))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        count_true_answers = sum(1 for opt, _ in ds if opt.startswith('\\True'))
        if 1 <= count_true_answers <= 3:
            break

    random.shuffle(ds)
    sa = [opt for opt, _ in ds]
    ss = [lg for _, lg in ds]

    loigiai = ''
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
