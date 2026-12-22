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

def bt_dang10_p1_b2_c4_hh6(self):
    dang = random.choice(['thang_can', 'chu_nhat'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.6);\n'
        '\\coordinate (B) at (120:1.6);\n'
        '\\coordinate (C) at (60:1.6);\n'
        '\\coordinate (D) at (0:1.6);\n'
        '\\coordinate (E) at (-60:1.6);\n'
        '\\coordinate (F) at (-120:1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\draw[line width=1pt] (A)--(C)--(E)--cycle;\n'
        '\\draw[line width=1pt] (B)--(D)--(F)--cycle;\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$};\n'
        '\\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if dang == 'thang_can':
        da = random.choice(['Tứ giác $ABCF$', 'Tứ giác $BCDE$', 'Tứ giác $CDEF$', 'Tứ giác $EFAB$'])
        s = ['Tứ giác $ABCO$', 'Tứ giác $BCDO$', 'Tứ giác $ABCE$', 'Tứ giác $ACDF$']
        # Note: ABCO is equilateral*2 -> hinh thoi! ABCE is neither hcn nor thang can!
        # Wait: ACDF IS a rectangle, wait A(180), C(60), D(0), F(-120) -> ACDF has AC // DF and AF // CD, AC = DF, AF = CD, angle 90 -> rectangle!
        # Avoid ACDF in distractors of thang can, instead use non-isosceles-trapezoid quads like ABDF? Wait ABDF has AB // DF? AB(180->120) dir 60 deg; DF(0->-120): D=(1.6,0), F=(-0.8,-1.386) -> dir 210 deg -> not parallel.
        s = random.sample(['Tứ giác $ABCE$', 'Tứ giác $BCDF$', 'Tứ giác $ACDE$', 'Tứ giác $ABDF$'], 3)
        noidungcauhoi = ('Quan sát hình lục giác đều $ABCDEF$ với các đường chéo như hình vẽ. Tứ giác nào sau đây là một hình thang cân có đáy lớn là đường chéo chính?\n%s' % (tikz))
        loigiai = (
            'Trong hình lục giác đều $ABCDEF$, các nửa hình lục giác gồm $ABCF, BCDE, CDEF, DEFA, EFAB, FABC$ đều là hình thang cân có đáy lớn là một đường chéo chính.\\\\'
            'Vậy đáp án đúng là %s.' % (da)
        )
    else:
        da = random.choice(['Tứ giác $ABDE$', 'Tứ giác $BCEF$', 'Tứ giác $CDFA$'])
        s = random.sample(['Tứ giác $ABCF$', 'Tứ giác $BCDE$', 'Tứ giác $ABCO$', 'Tứ giác $ABCE$'], 3)
        noidungcauhoi = ('Quan sát hình lục giác đều $ABCDEF$ với các đường chéo như hình vẽ. Tứ giác nào sau đây là hình chữ nhật?\n%s' % (tikz))
        loigiai = (
            'Trong hình lục giác đều $ABCDEF$, ba hình chữ nhật có bốn đỉnh là bốn đỉnh của lục giác đều gồm $ABDE, BCEF, CDFA$.\\\\'
            'Vậy đáp án đúng là %s.' % (da)
        )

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
