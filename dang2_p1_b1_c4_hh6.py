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

def bt_dang2_p1_b1_c4_hh6(self):
    # Dạng 2: Nhận biết hình tam giác đều qua hình vẽ
    kieu = random.choice(['A', 'B', 'C'])
    if kieu == 'A':
        da = 'Hình $(1)$'
        s = ['Hình $(2)$', 'Hình $(3)$', 'Cả Hình $(1)$ và Hình $(2)$', 'Cả Hình $(2)$ và Hình $(3)$']
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,0);\n'
            '\\coordinate (B1) at (2.4,0);\n'
            '\\coordinate (C1) at (1.2,2.08);\n'
            '\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;\n'
            '\\fill (A1) circle (1pt) (B1) circle (1pt) (C1) circle (1pt);\n'
            '\\node at (1.2,-0.55) {Hình $(1)$};\n'
            '\\coordinate (A2) at (4,0);\n'
            '\\coordinate (B2) at (7.2,0);\n'
            '\\coordinate (C2) at (4.8,1.8);\n'
            '\\draw[line width=1pt] (A2)--(B2)--(C2)--cycle;\n'
            '\\fill (A2) circle (1pt) (B2) circle (1pt) (C2) circle (1pt);\n'
            '\\node at (5.6,-0.55) {Hình $(2)$};\n'
            '\\coordinate (A3) at (8.5,0);\n'
            '\\coordinate (B3) at (11.5,0);\n'
            '\\coordinate (C3) at (8.5,2.2);\n'
            '\\draw[line width=1pt] (A3)--(B3)--(C3)--cycle;\n'
            '\\fill (A3) circle (1pt) (B3) circle (1pt) (C3) circle (1pt);\n'
            '\\node at (10,-0.55) {Hình $(3)$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        gt = 'Hình $(1)$ có ba cạnh bằng nhau và ba góc bằng nhau (mỗi góc $60^\\circ$) nên là tam giác đều; Hình $(2)$ và Hình $(3)$ có các cạnh không bằng nhau'
    elif kieu == 'B':
        da = 'Hình $(2)$'
        s = ['Hình $(1)$', 'Hình $(3)$', 'Cả Hình $(1)$ và Hình $(3)$', 'Không có hình nào']
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,0);\n'
            '\\coordinate (B1) at (3.2,0);\n'
            '\\coordinate (C1) at (0.7,1.9);\n'
            '\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;\n'
            '\\fill (A1) circle (1pt) (B1) circle (1pt) (C1) circle (1pt);\n'
            '\\node at (1.6,-0.55) {Hình $(1)$};\n'
            '\\coordinate (A2) at (4.5,0);\n'
            '\\coordinate (B2) at (6.9,0);\n'
            '\\coordinate (C2) at (5.7,2.08);\n'
            '\\draw[line width=1pt] (A2)--(B2)--(C2)--cycle;\n'
            '\\fill (A2) circle (1pt) (B2) circle (1pt) (C2) circle (1pt);\n'
            '\\node at (5.7,-0.55) {Hình $(2)$};\n'
            '\\coordinate (A3) at (8.2,0);\n'
            '\\coordinate (B3) at (11.6,0);\n'
            '\\coordinate (C3) at (11.0,1.5);\n'
            '\\draw[line width=1pt] (A3)--(B3)--(C3)--cycle;\n'
            '\\fill (A3) circle (1pt) (B3) circle (1pt) (C3) circle (1pt);\n'
            '\\node at (9.9,-0.55) {Hình $(3)$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        gt = 'Hình $(2)$ có ba cạnh bằng nhau và ba góc bằng nhau (mỗi góc $60^\\circ$) nên là tam giác đều; Hình $(1)$ và Hình $(3)$ có các cạnh không bằng nhau'
    else:
        da = 'Hình $(3)$'
        s = ['Hình $(1)$', 'Hình $(2)$', 'Cả Hình $(1)$ và Hình $(2)$', 'Không có hình nào']
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A1) at (0,0);\n'
            '\\coordinate (B1) at (2.8,0);\n'
            '\\coordinate (C1) at (0,2.1);\n'
            '\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;\n'
            '\\fill (A1) circle (1pt) (B1) circle (1pt) (C1) circle (1pt);\n'
            '\\node at (1.4,-0.55) {Hình $(1)$};\n'
            '\\coordinate (A2) at (4.0,0);\n'
            '\\coordinate (B2) at (7.4,0);\n'
            '\\coordinate (C2) at (6.7,1.7);\n'
            '\\draw[line width=1pt] (A2)--(B2)--(C2)--cycle;\n'
            '\\fill (A2) circle (1pt) (B2) circle (1pt) (C2) circle (1pt);\n'
            '\\node at (5.7,-0.55) {Hình $(2)$};\n'
            '\\coordinate (A3) at (8.5,0);\n'
            '\\coordinate (B3) at (10.9,0);\n'
            '\\coordinate (C3) at (9.7,2.08);\n'
            '\\draw[line width=1pt] (A3)--(B3)--(C3)--cycle;\n'
            '\\fill (A3) circle (1pt) (B3) circle (1pt) (C3) circle (1pt);\n'
            '\\node at (9.7,-0.55) {Hình $(3)$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        gt = 'Hình $(3)$ có ba cạnh bằng nhau và ba góc bằng nhau (mỗi góc $60^\\circ$) nên là tam giác đều; Hình $(1)$ và Hình $(2)$ có các cạnh không bằng nhau'

    das1, das2, das3 = random.sample(s, 3)
    noidungcauhoi = ('Quan sát các hình vẽ dưới đây và cho biết hình nào là hình tam giác đều:\n%s' % (tikz))
    loigiai = ('%s.\\\\Vậy đáp án đúng là %s.' % (gt, da))

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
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
