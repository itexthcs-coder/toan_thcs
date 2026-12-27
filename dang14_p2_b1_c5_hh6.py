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

def bt_dang14_p2_b1_c5_hh6(self):
    # Dạng 14: Phân tích tứ giác tạo bởi bốn điểm đối xứng qua hai trục vuông góc trên lưới ô vuông (TikZ)
    loai = random.choice(['hcn', 'hv'])
    u = random.choice([1, 2, 3])
    if loai == 'hcn':
        ox, oy = 3, 2
        ten_h = 'hình chữ nhật (không phải hình vuông)'
        so_truc = 2
        ab = 2 * ox * u
        ad = 2 * oy * u
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (5,4);\n'
            '\\draw[line width=1pt, dashed] (2.5,-0.3)--(2.5,4.3) node[above] {$d_1$};\n'
            '\\draw[line width=1pt, dashed] (-0.3,2.0)--(5.3,2.0) node[right] {$d_2$};\n'
            '\\coordinate (A) at (1.0,3.0);\n'
            '\\coordinate (B) at (4.0,3.0);\n'
            '\\coordinate (C) at (4.0,1.0);\n'
            '\\coordinate (D) at (1.0,1.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\fill (A) circle (1.5pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1.5pt) node[below left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
    else:
        ox, oy = 2, 2
        ten_h = 'hình vuông'
        so_truc = 4
        ab = 2 * ox * u
        ad = 2 * oy * u
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (4,4);\n'
            '\\draw[line width=1pt, dashed] (2.0,-0.3)--(2.0,4.3) node[above] {$d_1$};\n'
            '\\draw[line width=1pt, dashed] (-0.3,2.0)--(4.3,2.0) node[right] {$d_2$};\n'
            '\\coordinate (A) at (1.0,3.0);\n'
            '\\coordinate (B) at (3.0,3.0);\n'
            '\\coordinate (C) at (3.0,1.0);\n'
            '\\coordinate (D) at (1.0,1.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\fill (A) circle (1.5pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1.5pt) node[below left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

    dt = ab * ad
    cv = 2 * (ab + ad)

    noidungcauhoi = (
        'Trên lưới ô vuông (mỗi cạnh ô vuông nhỏ dài $%s\\text{ cm}$) có hai đường thẳng vuông góc $d_1$ và $d_2$. Điểm $A$ nằm phía trên $d_2$ và bên trái $d_1$, cách $d_1$ là $%s$ ô và cách $d_2$ là $%s$ ô. Lấy $B$ chồng khít với $A$ khi gấp theo $d_1$, lấy $D$ chồng khít với $A$ khi gấp theo $d_2$ và $C$ chồng khít với $B$ khi gấp theo $d_2$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (u, ox, oy, tikz)
    )

    l1 = [
        ('\\True Tứ giác $ABCD$ là %s' % (ten_h),
         'Đúng. Do $d_1 \\perp d_2$, các phép gấp đối xứng cho thấy $AB = %s$ ô, $AD = %s$ ô và bốn góc đều vuông. Vậy $ABCD$ là %s.' % (2 * ox, 2 * oy, ten_h)),
        ('Tứ giác $ABCD$ là hình thang cân có hai đáy không bằng nhau',
         'Sai. Cạnh $AB$ bằng cạnh $CD$ và đều song song $d_2$, cạnh $AD$ bằng $BC$ và vuông góc $AB$, nên $ABCD$ là %s.' % (ten_h))
    ]
    l2 = [
        ('\\True Cả hai đường thẳng $d_1$ và $d_2$ đều là trục đối xứng của tứ giác $ABCD$',
         'Đúng. Vì $d_1$ đi qua trung điểm hai cạnh đối $AB, CD$ và $d_2$ đi qua trung điểm hai cạnh đối $AD, BC$ nên cả hai đều là trục đối xứng của $ABCD$.'),
        ('Chỉ có đường thẳng $d_1$ là trục đối xứng của tứ giác $ABCD$',
         'Sai. Cả $d_1$ và $d_2$ đều đi qua trung điểm các cặp cạnh đối diện nên đều là trục đối xứng của $ABCD$.')
    ]
    l3 = [
        ('\\True Tứ giác $ABCD$ có tất cả $%s$ trục đối xứng' % (so_truc),
         'Đúng. Vì $ABCD$ là %s nên có đúng $%s$ trục đối xứng.' % (ten_h, so_truc)),
        ('Tứ giác $ABCD$ có đúng $%s$ trục đối xứng' % (4 if so_truc == 2 else 2),
         'Sai. Tứ giác $ABCD$ là %s nên có tất cả $%s$ trục đối xứng.' % (ten_h, so_truc))
    ]
    l4 = [
        ('\\True Chu vi và diện tích của tứ giác $ABCD$ lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}^2$' % (cv, dt),
         'Đúng. Ta có $AB = %s \\cdot %s = %s\\text{ cm}$ và $AD = %s \\cdot %s = %s\\text{ cm}$. Chu vi là $2(%s + %s) = %s\\text{ cm}$, diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.' % (2 * ox, u, ab, 2 * oy, u, ad, ab, ad, cv, ab, ad, dt)),
        ('Diện tích của tứ giác $ABCD$ bằng $%s\\text{ cm}^2$' % (dt // 2),
         'Sai. Độ dài hai cạnh là $AB = %s\\text{ cm}$ và $AD = %s\\text{ cm}$ nên diện tích tứ giác $ABCD$ bằng $%s \\cdot %s = %s\\text{ cm}^2$.' % (ab, ad, ab, ad, dt))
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
