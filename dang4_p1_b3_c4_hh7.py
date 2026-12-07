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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang4_p1_b3_c4_hh7(self):
    # Dạng 4: Nhận biết điều kiện thiếu để hai tam giác bằng nhau theo (g.c.g)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_tam_giac = [
            (('P', 'Q', 'R'), ('X', 'Y', 'Z')),
            (('A', 'B', 'C'), ('D', 'E', 'F')),
            (('M', 'N', 'P'), ('H', 'I', 'K')),
            (('D', 'E', 'F'), ('G', 'H', 'K'))
        ]
        (P, Q, R), (X, Y, Z) = random.choice(bo_tam_giac)
        
        chon = random.choice([1, 2, 3])
        if chon == 1:
            g1_a, g2_a = P, Q
            g1_b, g2_b = X, Y
            dk_dung = '%s%s = %s%s' % (P, Q, X, Y)
            dk_s1 = '%s%s = %s%s' % (P, R, X, Z)
            dk_s2 = '%s%s = %s%s' % (Q, R, Y, Z)
            dk_s3 = '\\widehat{%s} = \\widehat{%s}' % (R, Z)
            c_a, c_b = P + Q, X + Y
        elif chon == 2:
            g1_a, g2_a = Q, R
            g1_b, g2_b = Y, Z
            dk_dung = '%s%s = %s%s' % (Q, R, Y, Z)
            dk_s1 = '%s%s = %s%s' % (P, Q, X, Y)
            dk_s2 = '%s%s = %s%s' % (P, R, X, Z)
            dk_s3 = '\\widehat{%s} = \\widehat{%s}' % (P, X)
            c_a, c_b = Q + R, Y + Z
        else:
            g1_a, g2_a = P, R
            g1_b, g2_b = X, Z
            dk_dung = '%s%s = %s%s' % (P, R, X, Z)
            dk_s1 = '%s%s = %s%s' % (P, Q, X, Y)
            dk_s2 = '%s%s = %s%s' % (Q, R, Y, Z)
            dk_s3 = '\\widehat{%s} = \\widehat{%s}' % (Q, Y)
            c_a, c_b = P + R, X + Z

        hinh_ve = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\coordinate (P) at (0,0);'
            '\\coordinate (Q) at (2.8,0);'
            '\\coordinate (R) at (1.1,2.1);'
            '\\coordinate (X) at (4.2,0);'
            '\\coordinate (Y) at (7.0,0);'
            '\\coordinate (Z) at (5.3,2.1);'
            '\\draw[line width=1pt] (P)--(Q)--(R)--cycle;'
            '\\draw[line width=1pt] (X)--(Y)--(Z)--cycle;'
            '\\fill (P) circle (1pt) node[below left] {$%s$};'
            '\\fill (Q) circle (1pt) node[below right] {$%s$};'
            '\\fill (R) circle (1pt) node[above] {$%s$};'
            '\\fill (X) circle (1pt) node[below left] {$%s$};'
            '\\fill (Y) circle (1pt) node[below right] {$%s$};'
            '\\fill (Z) circle (1pt) node[above] {$%s$};'
            '\\end{tikzpicture}'
            '\\end{center}'
        ) % (P, Q, R, X, Y, Z)

        du = ['$%s$' % dk_dung]
        da = random.choice(du)
        s = ['$%s$' % dk_s1, '$%s$' % dk_s2, '$%s$' % dk_s3]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            'Cho $\\triangle %s%s%s$ và $\\triangle %s%s%s$ có $\\widehat{%s} = \\widehat{%s}$ và $\\widehat{%s} = \\widehat{%s}$. Điều kiện nào sau đây giúp kết luận $\\triangle %s%s%s = \\triangle %s%s%s$ theo trường hợp góc - cạnh - góc (g.c.g)?%s'
            % (P, Q, R, X, Y, Z, g1_a, g1_b, g2_a, g2_b, P, Q, R, X, Y, Z, hinh_ve)
        )
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            'Trong $\\triangle %s%s%s$, hai góc $\\widehat{%s}$ và $\\widehat{%s}$ là hai góc kề cạnh $%s$.\\'
            'Trong $\\triangle %s%s%s$, hai góc $\\widehat{%s}$ và $\\widehat{%s}$ là hai góc kề cạnh $%s$.\\'
            'Theo trường hợp bằng nhau góc - cạnh - góc (g.c.g), cần thêm điều kiện $%s$.'
            % (P, Q, R, g1_a, g2_a, c_a, X, Y, Z, g1_b, g2_b, c_b, dk_dung)
        )

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \\n' +
               '\\begin{ex}\\n' +
               str(noidungcauhoi) + '\\n\\choice \\n' +
               '{' + str(list_1[1]) + '}\\n' +
               '{' + str(list_1[2]) + '}\\n' +
               '{' + str(list_1[3]) + '}\\n' +
               '{' + str(list_1[0]) + '}\\n' +
               '\\loigiai{' + str(loigiai) + '}\\n' +
               '\\end{ex}\\n \\end{minipage} \\n\\n')
    return content
