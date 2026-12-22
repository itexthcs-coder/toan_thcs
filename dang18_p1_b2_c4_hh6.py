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

def bt_dang18_p1_b2_c4_hh6(self):
    a = random.randint(3, 12)
    b = 3 * a
    cv_ht = 4 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.55, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1, dotted] (0,0) grid (10,5);\n'
        '\\coordinate (A) at (1,3);\n'
        '\\coordinate (B) at (3,4);\n'
        '\\coordinate (C) at (9,1);\n'
        '\\coordinate (D) at (7,0);\n'
        '\\coordinate (E) at (5,3);\n'
        '\\coordinate (F) at (3,2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (E)--(F);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    dang = random.choice(['do_dai', 'chu_vi'])

    if dang == 'do_dai':
        da = '$%s\\text{ cm}$' % (a)
        pool = list(dict.fromkeys([v for v in [b, b - a, 2 * a, a + 2] if v > 0 and v != a]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}, BC = %s\\text{ cm}$. Lấy điểm $E$ trên đoạn $BC$ và điểm $F$ trên đoạn $AD$ sao cho tứ giác $ABEF$ là hình thoi (như hình vẽ). Độ dài đoạn thẳng $BE$ bằng:\n%s' % (a, b, tikz))
        loigiai = ('Vì $ABEF$ là hình thoi nên bốn cạnh bằng nhau: $AB = BE = EF = FA = %s\\text{ cm}$.' % (a))
    else:
        da = '$%s\\text{ cm}$' % (cv_ht)
        pool = list(dict.fromkeys([v for v in [2 * (a + b), 3 * a, 2 * a + 2 * b, cv_ht + 4] if v > 0 and v != cv_ht]))
        s = ['$%s\\text{ cm}$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}, BC = %s\\text{ cm}$. Lấy điểm $E$ trên đoạn $BC$ và điểm $F$ trên đoạn $AD$ sao cho tứ giác $ABEF$ là hình thoi (như hình vẽ). Chu vi của hình thoi $ABEF$ bằng:\n%s' % (a, b, tikz))
        loigiai = ('Vì $ABEF$ là hình thoi cạnh $AB = %s\\text{ cm}$ nên chu vi hình thoi $ABEF$ là: $4 \\cdot %s = %s\\text{ (cm)}$.' % (a, a, cv_ht))

    list_1 = ['\\True ' + str(da)] + s
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
