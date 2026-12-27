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

def bt_dang6_p2_b1_c5_hh6(self):
    # Dạng 6: Phân tích hình thang cân ABCD có trục đối xứng MN và các kích thước (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    am = random.choice([2, 3, 4])
    nd = am + random.choice([2, 3, 4])
    ad = random.choice([5, 6, 7])
    h = random.choice([3, 4])
    while h >= ad:
        h = 3
    ab = 2 * am
    cd = 2 * nd
    cv = ab + cd + 2 * ad
    dt = ((ab + cd) * h) // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,0);\n'
        '\\coordinate (K) at (2.4,0);\n'
        '\\coordinate (%s) at (4.8,0);\n'
        '\\coordinate (%s) at (3.6,2.2);\n'
        '\\coordinate (I) at (2.4,2.2);\n'
        '\\coordinate (%s) at (1.2,2.2);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.4,-0.4)--(2.4,2.7) node[above] {$d$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\fill (K) circle (1pt) node[below right] {$K$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d3, d2, d1, d0, d0, d1, d2, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình thang cân $%s$ ($%s%s // %s%s$, $%s%s < %s%s$) có đường thẳng $d$ đi qua trung điểm $I$ của đáy nhỏ $%s%s$ và trung điểm $K$ của đáy lớn $%s%s$ làm trục đối xứng. Biết $%sI = %s\\text{ cm}$, $K%s = %s\\text{ cm}$, cạnh bên $%s%s = %s\\text{ cm}$ và chiều cao $IK = %s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, d0, d1, d2, d3, d0, d1, d2, d3, d0, d1, d2, d3, d0, am, d3, nd, d0, d3, ad, h, tikz)
    )

    l1 = [
        ('\\True Đường thẳng $d$ là trục đối xứng duy nhất của hình thang cân $%s$' % (ten),
         'Đúng. Hình thang cân có hai đáy không bằng nhau ($%s\\text{ cm} < %s\\text{ cm}$) chỉ có duy nhất $1$ trục đối xứng là đường thẳng đi qua trung điểm hai đáy.' % (ab, cd)),
        ('Hình thang cân $%s$ có $2$ trục đối xứng là $d$ và đường thẳng nối trung điểm hai cạnh bên' % (ten),
         'Sai. Đường thẳng nối trung điểm hai cạnh bên chia hình thang cân thành hai hình có hai đáy khác độ dài ($%s\\text{ cm}$ và $%s\\text{ cm}$) nên không chồng khít khi gấp.' % (ab, cd))
    ]
    l2 = [
        ('\\True Độ dài đáy nhỏ $%s%s = %s\\text{ cm}$ và đáy lớn $%s%s = %s\\text{ cm}$' % (d0, d1, ab, d2, d3, cd),
         'Đúng. Vì $I, K$ lần lượt là trung điểm của $%s%s$ và $%s%s$ nên $%s%s = 2 \\cdot %s = %s\\text{ cm}$ và $%s%s = 2 \\cdot %s = %s\\text{ cm}$.' % (d0, d1, d2, d3, d0, d1, am, ab, d2, d3, nd, cd)),
        ('Độ dài đáy lớn $%s%s$ bằng $%s\\text{ cm}$' % (d2, d3, nd + am),
         'Sai. Vì $K$ là trung điểm $%s%s$ và $K%s = %s\\text{ cm}$ nên $%s%s = 2 \\cdot %s = %s\\text{ cm}$.' % (d2, d3, d3, nd, d2, d3, nd, cd))
    ]
    l3 = [
        ('\\True Chu vi của hình thang cân $%s$ bằng $%s\\text{ cm}$' % (ten, cv),
         'Đúng. Khi gấp theo $d$, cạnh bên $%s%s$ chồng khít lên cạnh bên $%s%s$ nên $%s%s = %s%s = %s\\text{ cm}$. Chu vi là $%s + %s + %s + %s = %s\\text{ cm}$.' % (d0, d3, d1, d2, d1, d2, d0, d3, ad, ab, cd, ad, ad, cv)),
        ('Chu vi của hình thang cân $%s$ bằng $%s\\text{ cm}$' % (ten, ab + cd + ad),
         'Sai. Hình thang cân có hai cạnh bên cùng bằng $%s\\text{ cm}$ nên chu vi là $%s + %s + 2 \\cdot %s = %s\\text{ cm}$.' % (ad, ab, cd, ad, cv))
    ]
    l4 = [
        ('\\True Diện tích của hình thang cân $%s$ bằng $%s\\text{ cm}^2$' % (ten, dt),
         'Đúng. Diện tích hình thang cân $%s$ là $\\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ cm}^2$.' % (ten, ab, cd, h, dt)),
        ('Diện tích của hình thang cân $%s$ bằng $%s\\text{ cm}^2$' % (ten, (ab + cd) * h),
         'Sai. Theo công thức tính diện tích hình thang, ta phải chia cho $2$: $S = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ cm}^2$.' % (ab, cd, h, dt))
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
