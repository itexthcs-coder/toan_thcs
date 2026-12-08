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

def bt_dang12_p3_b3_c5_ds7(self):
    # Dạng 12: Tính hiệu giá trị giữa hai đường thẳng tại mốc thời gian lẻ trên biểu đồ kép
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x1 = 1
            dx = random.choice([4, 5])
            x2 = x1 + dx
            v1 = random.choice([2, 3, 4])
            v2 = random.choice([3, 4, 5, 6])
            d1_start = randint(36, 52)
            d1_end = d1_start - dx * v1
            d2_start = randint(12, 24)
            d2_end = d2_start + dx * v2
            
            x_le = x1 + random.choice([2.5, 3.5])
            if x_le < x2:
                val1 = d1_start - v1 * (x_le - x1)
                val2 = d2_start + v2 * (x_le - x1)
                hieu = val1 - val2
                kq_str = fmt_num(hieu)
                if len(kq_str) <= 4 and hieu != 0:
                    break
        
        x_le_s = fmt_num(x_le)
        dx_le_s = fmt_num(x_le - x1)
        val1_s = fmt_num(val1)
        val2_s = fmt_num(val2)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {$x$};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.6) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.5,0) -- (4.5,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1,3.0) -- (4.5,1.4);\n'
            '\\draw[line width=1pt, dashed] (1,1.0) -- (4.5,2.8);\n'
            '\\fill (1,3.0) circle (1pt) node[left] {$%s$ ($d_1$)};\n'
            '\\fill (4.5,1.4) circle (1pt) node[right] {$%s$};\n'
            '\\fill (1,1.0) circle (1pt) node[left] {$%s$ ($d_2$)};\n'
            '\\fill (4.5,2.8) circle (1pt) node[right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (x1, x2, d1_start, d1_end, d2_start, d2_end)
        )
        
        noidungcauhoi = (
            'Trên biểu đồ đoạn thẳng kép dưới đây, tại mốc $x = %s$, đường $d_1$ (nét liền) có giá trị $%s$ và đường $d_2$ (nét đứt) có giá trị $%s$. Tại mốc $x = %s$, đường $d_1$ có giá trị $%s$ và đường $d_2$ có giá trị $%s$.\n%s\n'
            'Coi đồ thị mỗi đường từ $x = %s$ đến $x = %s$ là các đoạn thẳng. Tính hiệu giá trị của $d_1$ trừ đi giá trị của $d_2$ tại mốc $x = %s$.'
            % (x1, d1_start, d2_start, x2, d1_end, d2_end, tikz, x1, x2, x_le_s)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Từ mốc $x = %s$ đến $x = %s$ (khoảng cách $%s - %s = %s$ đơn vị):\\\\ '
            '- Đường $d_1$ giảm đều mỗi đơn vị là: $\\dfrac{%s - %s}{%s} = %s$. Tại $x = %s$, giá trị của $d_1$ là: $%s - %s \\cdot (%s - %s) = %s - %s \\cdot %s = %s$.\\\\ '
            '- Đường $d_2$ tăng đều mỗi đơn vị là: $\\dfrac{%s - %s}{%s} = %s$. Tại $x = %s$, giá trị của $d_2$ là: $%s + %s \\cdot (%s - %s) = %s + %s \\cdot %s = %s$.\\\\ '
            'Hiệu giá trị của $d_1$ trừ đi giá trị của $d_2$ tại mốc $x = %s$ là: $%s - %s = %s$.'
            % (x1, x2, x2, x1, dx,
               d1_start, d1_end, dx, v1, x_le_s, d1_start, v1, x_le_s, x1, d1_start, v1, dx_le_s, val1_s,
               d2_end, d2_start, dx, v2, x_le_s, d2_start, v2, x_le_s, x1, d2_start, v2, dx_le_s, val2_s,
               x_le_s, val1_s, val2_s, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
