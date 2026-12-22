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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang16_p1_b3_c4_hh6(self):
    # OA = a_cm, BF = 1,732 * a -> dung bo so dep gan dung SGK (OA=6, BF=10.4) hoac boi 2, 3, 4:
    pairs = [
        (3, '5,2', Decimal('5.2')),
        (6, '10,4', Decimal('10.4')),
        (9, '15,6', Decimal('15.6')),
        (12, '20,8', Decimal('20.8')),
    ]
    oa, bf_str, bf_dec = random.choice(pairs)
    s_thoi = (Decimal('0.5') * Decimal(str(oa)) * bf_dec).normalize()
    s_luc = (Decimal('3') * s_thoi).normalize()
    dang = random.choice(['thoi', 'luc_giac'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.4); \\coordinate (B) at (120:1.4);\n'
        '\\coordinate (C) at (60:1.4); \\coordinate (D) at (0:1.4);\n'
        '\\coordinate (E) at (-60:1.4); \\coordinate (F) at (-120:1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F) (B)--(F);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if dang == 'thoi':
        da = '$%s\\text{ cm}^2$' % (fmt_dec(s_thoi))
        pool = [fmt_dec(x) for x in [Decimal(str(oa)) * bf_dec, s_luc, s_thoi + Decimal('6'), s_thoi - Decimal('3')] if x != s_thoi]
        s = ['$%s\\text{ cm}^2$' % x for x in pool[:3]]
        noidungcauhoi = ('Cho hình lục giác đều $ABCDEF$ tâm $O$ như hình vẽ, biết $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$. Diện tích của hình thoi $ABOF$ là:\n%s' % (oa, bf_str, tikz))
        loigiai = ('Hình thoi $ABOF$ có hai đường chéo là $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$, nên diện tích là:\\\\$S_{ABOF} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (oa, bf_str, oa, bf_str, fmt_dec(s_thoi)))
    else:
        da = '$%s\\text{ cm}^2$' % (fmt_dec(s_luc))
        pool = [fmt_dec(x) for x in [s_thoi, Decimal('2') * s_thoi, Decimal('6') * s_thoi, s_luc + Decimal('10')] if x != s_luc]
        s = ['$%s\\text{ cm}^2$' % x for x in pool[:3]]
        noidungcauhoi = ('Cho hình lục giác đều $ABCDEF$ tâm $O$ như hình vẽ, biết $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$. Diện tích của hình lục giác đều $ABCDEF$ là:\n%s' % (oa, bf_str, tikz))
        loigiai = (
            'Hình thoi $ABOF$ gồm $2$ tam giác đều nhỏ ($OAB$ và $OAF$) có diện tích là: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vì lục giác đều $ABCDEF$ gồm $6$ tam giác đều nhỏ bằng nhau nên diện tích gấp $3$ lần diện tích hình thoi $ABOF$:\\\\'
            '$S_{ABCDEF} = 3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'
            % (oa, bf_str, fmt_dec(s_thoi), fmt_dec(s_thoi), fmt_dec(s_luc))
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
