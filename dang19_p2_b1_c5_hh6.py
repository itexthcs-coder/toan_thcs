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

def bt_dang19_p2_b1_c5_hh6(self):
    # Dạng 19: Bài toán thực tế thiết kế khung cửa sổ gỗ hình thang cân có thanh nan đối xứng (TikZ)
    m = random.choice([25, 30, 35])
    n = m + random.choice([15, 20, 25])
    c = random.choice([60, 65, 70])
    h = random.choice([50, 56])
    ab = 2 * m
    cd = 2 * n
    vien = ab + cd + 2 * c
    tong_go = vien + h
    dt_kinh = ((ab + cd) * h) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (N) at (2.5,0);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (B) at (3.8,2.2);\n'
        '\\coordinate (M) at (2.5,2.2);\n'
        '\\coordinate (A) at (1.2,2.2);\n'
        '\\draw[line width=1.2pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (M)--(N);\n'
        '\\draw[line width=0.8pt, dashed] (2.5,-0.35)--(2.5,2.65) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[below right] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một người thợ mộc làm một khung cửa sổ hình thang cân $ABCD$ ($AB // CD$) có lắp thêm một thanh nan gỗ thẳng đứng $MN$ nối trung điểm $M$ của cạnh trên $AB$ với trung điểm $N$ của cạnh dưới $CD$ (như hình vẽ). Biết $AM = %s\\text{ cm}$, $ND = %s\\text{ cm}$, cạnh bên $AD = %s\\text{ cm}$ và chiều cao $MN = %s\\text{ cm}$. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (m, n, c, h, tikz)
    )

    l1 = [
        ('\\True Đường thẳng $d$ chứa thanh nan $MN$ là trục đối xứng duy nhất của khung cửa sổ $ABCD$',
         'Đúng. Hình thang cân $ABCD$ có hai đáy không bằng nhau ($%s\\text{ cm} < %s\\text{ cm}$) nên chỉ có duy nhất $1$ trục đối xứng là đường thẳng đi qua trung điểm hai đáy $M$ và $N$.' % (ab, cd)),
        ('Thanh ngang đi qua trung điểm hai cạnh bên $AD$ và $BC$ cũng là một trục đối xứng của khung cửa sổ',
         'Sai. Hai đáy trên và dưới không bằng nhau ($%s\\text{ cm} \\neq %s\\text{ cm}$) nên đường thẳng nối trung điểm hai cạnh bên không phải trục đối xứng.' % (ab, cd))
    ]
    l2 = [
        ('\\True Hai bên cửa sổ $AMND$ và $BMNC$ hoàn toàn đối xứng nhau, nên độ dài hai cạnh bên $BC = AD = %s\\text{ cm}$' % (c),
         'Đúng. Khi gấp theo trục đối xứng $d$, nửa $AMND$ chồng khít lên nửa $BMNC$, do đó $MB = AM = %s\\text{ cm}$, $NC = ND = %s\\text{ cm}$ và $BC = AD = %s\\text{ cm}$.' % (m, n, c)),
        ('Độ dài cạnh dưới $CD$ bằng $%s\\text{ cm}$' % (n + m),
         'Sai. Vì $N$ là trung điểm $CD$ nên $CD = 2 \\cdot ND = 2 \\cdot %s = %s\\text{ cm}$.' % (n, cd))
    ]
    l3 = [
        ('\\True Tổng độ dài thanh gỗ cần dùng để làm viền khung $ABCD$ và thanh nan $MN$ là $%s\\text{ cm}$' % (tong_go),
         'Đúng. Ta có $AB = 2 \\cdot %s = %s\\text{ cm}$, $CD = 2 \\cdot %s = %s\\text{ cm}$. Viền ngoài dài $%s + %s + 2 \\cdot %s = %s\\text{ cm}$, cộng thanh $MN = %s\\text{ cm}$ thành $%s\\text{ cm}$.' % (m, ab, n, cd, ab, cd, c, vien, h, tong_go)),
        ('Chu vi phần viền ngoài khung cửa sổ $ABCD$ bằng $%s\\text{ cm}$' % (ab + cd + c),
         'Sai. Khung ngoài gồm đáy trên $%s\\text{ cm}$, đáy dưới $%s\\text{ cm}$ và hai cạnh bên cùng bằng $%s\\text{ cm}$ nên chu vi viền ngoài là $%s\\text{ cm}$.' % (ab, cd, c, vien))
    ]
    l4 = [
        ('\\True Tổng diện tích bề mặt kính lắp vừa khít khung $ABCD$ bằng $%s\\text{ cm}^2$' % (dt_kinh),
         'Đúng. Diện tích hình thang cân $ABCD$ là $\\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ cm}^2$.' % (ab, cd, h, dt_kinh)),
        ('Nếu lắp một chốt cài trên cạnh $AD$ cách $A$ một đoạn $20\\text{ cm}$ thì vị trí đối xứng với nó trên cạnh $BC$ phải cách đỉnh $C$ đúng $20\\text{ cm}$',
         'Sai. Khi gấp theo trục $d$, đỉnh $A$ trùng với đỉnh $B$, nên điểm đối xứng trên $BC$ phải cách đỉnh $B$ (không phải $C$) một đoạn $20\\text{ cm}$.')
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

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
