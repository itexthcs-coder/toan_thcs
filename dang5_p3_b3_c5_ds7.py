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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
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

def fmt_num(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = str(round(float(val), 4))
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang5_p3_b3_c5_ds7(self):
    # Dạng 5: So sánh tốc độ biến thiên (độ dốc) giữa hai giai đoạn trên biểu đồ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            t1 = 1
            dt1 = random.choice([2, 3, 4])
            t2 = t1 + dt1
            dt2 = random.choice([2, 3, 4])
            t3 = t2 + dt2
            v2 = random.choice([2, 2.5, 3, 4])
            ti_so = random.choice([1.5, 2, 2.5, 3])
            v1 = v2 * ti_so
            y1 = randint(8, 16)
            y2 = y1 + dt1 * v1
            y3 = y2 + dt2 * v2
            kq_str = fmt_num(ti_so)
            if y2 == int(y2) and y3 == int(y3):
                y2 = int(y2)
                y3 = int(y3)
                break
        
        v1_str = fmt_num(v1)
        v2_str = fmt_num(v2)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Mốc};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (3.0,0) -- (3.0,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.8,0) -- (4.8,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1,0.9) -- (3.0,2.5) -- (4.8,3.1);\n'
            '\\fill (1,0.9) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (3.0,2.5) circle (1pt) node[above] {$%s$};\n'
            '\\fill (4.8,3.1) circle (1pt) node[above] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (t1, t2, t3, y1, y2, y3)
        )
        
        noidungcauhoi = (
            'Trên một biểu đồ đoạn thẳng như hình vẽ dưới đây, trong giai đoạn I (từ mốc $%s$ đến mốc $%s$) giá trị tăng từ $%s$ lên $%s$. Trong giai đoạn II (từ mốc $%s$ đến mốc $%s$) giá trị tăng từ $%s$ lên $%s$.\n%s\n'
            'Tốc độ tăng trung bình mỗi mốc thời gian ở giai đoạn I gấp bao nhiêu lần tốc độ tăng trung bình ở giai đoạn II?'
            % (t1, t2, y1, y2, t2, t3, y2, y3, tikz)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Tốc độ tăng trung bình mỗi mốc thời gian ở giai đoạn I (từ mốc $%s$ đến mốc $%s$) là:\\\\ '
            '$\\dfrac{%s - %s}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\ '
            'Tốc độ tăng trung bình mỗi mốc thời gian ở giai đoạn II (từ mốc $%s$ đến mốc $%s$) là:\\\\ '
            '$\\dfrac{%s - %s}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\ '
            'Vậy tốc độ tăng trung bình ở giai đoạn I gấp số lần tốc độ tăng trung bình ở giai đoạn II là:\\\\ '
            '$\\dfrac{%s}{%s} = %s$.'
            % (t1, t2, y2, y1, t2, t1, y2 - y1, dt1, v1_str,
               t2, t3, y3, y2, t3, t2, y3 - y2, dt2, v2_str,
               v1_str, v2_str, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
