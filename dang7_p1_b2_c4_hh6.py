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

def bt_dang7_p1_b2_c4_hh6(self):
    kieu = random.choice(['ngang', 'dung'])
    if kieu == 'ngang':
        da = 'Hình thang cân $MNPQ$'
        s = ['Tứ giác $DEFG$', 'Tứ giác $HKRS$', 'Không có hình nào là hình thang cân']
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.55, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=1, dotted] (0,0) grid (14,5);\n'
            '\\coordinate (Q) at (1,1); \\coordinate (P) at (5,1); \\coordinate (N) at (4,3); \\coordinate (M) at (2,3);\n'
            '\\draw[line width=1pt] (Q)--(P)--(N)--(M)--cycle;\n'
            '\\fill (Q) circle (1pt) node[below left] {$Q$}; \\fill (P) circle (1pt) node[below right] {$P$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$}; \\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\coordinate (D) at (7,1); \\coordinate (E) at (9,1); \\coordinate (F) at (9,4); \\coordinate (G) at (7,3);\n'
            '\\draw[line width=1pt] (D)--(E)--(F)--(G)--cycle;\n'
            '\\fill (D) circle (1pt) node[below left] {$D$}; \\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$}; \\fill (G) circle (1pt) node[above left] {$G$};\n'
            '\\coordinate (H) at (11,1); \\coordinate (K) at (13,1); \\coordinate (R) at (12,4); \\coordinate (S) at (11,3);\n'
            '\\draw[line width=1pt] (H)--(K)--(R)--(S)--cycle;\n'
            '\\fill (H) circle (1pt) node[below left] {$H$}; \\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\fill (R) circle (1pt) node[above right] {$R$}; \\fill (S) circle (1pt) node[above left] {$S$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        gt = 'Hình $MNPQ$ có hai đáy $MN // QP$ (dài $2$ và $4$ ô) và hai cạnh bên $MQ, NP$ đối xứng nhau trên lưới ô vuông nên bằng nhau, do đó $MNPQ$ là hình thang cân. Hình $DEFG$ là hình thang vuông; tứ giác $HKRS$ không có hai cạnh bên bằng nhau'
    else:
        da = 'Hình thang cân $IHJK$'
        s = ['Tứ giác $DEFG$', 'Tứ giác $ABPQ$', 'Không có hình nào là hình thang cân']
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.55, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[step=1, dotted] (0,0) grid (14,5);\n'
            '\\coordinate (D) at (1,1); \\coordinate (E) at (4,1); \\coordinate (F) at (4,4); \\coordinate (G) at (1,2);\n'
            '\\draw[line width=1pt] (D)--(E)--(F)--(G)--cycle;\n'
            '\\fill (D) circle (1pt) node[below left] {$D$}; \\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$}; \\fill (G) circle (1pt) node[above left] {$G$};\n'
            '\\coordinate (I) at (6,1); \\coordinate (K) at (8,2); \\coordinate (H) at (8,3); \\coordinate (J) at (6,4);\n'
            '\\draw[line width=1pt] (I)--(K)--(H)--(J)--cycle;\n'
            '\\fill (I) circle (1pt) node[below left] {$I$}; \\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\fill (H) circle (1pt) node[above right] {$H$}; \\fill (J) circle (1pt) node[above left] {$J$};\n'
            '\\coordinate (A) at (10,1); \\coordinate (B) at (13,1); \\coordinate (P) at (12,4); \\coordinate (Q) at (10,3);\n'
            '\\draw[line width=1pt] (A)--(B)--(P)--(Q)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (P) circle (1pt) node[above right] {$P$}; \\fill (Q) circle (1pt) node[above left] {$Q$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        gt = 'Hình $IHJK$ có hai đáy đứng song song $IJ // KH$ (dài $3$ ô và $1$ ô) và hai cạnh bên $IK, JH$ đối xứng nhau trên lưới ô vuông nên bằng nhau, do đó $IHJK$ là hình thang cân'
    noidungcauhoi = ('Quan sát các tứ giác vẽ trên lưới ô vuông dưới đây. Hình nào là hình thang cân?\n%s' % (tikz))
    loigiai = ('%s.' % (gt))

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
