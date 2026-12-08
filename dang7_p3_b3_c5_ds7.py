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

def bt_dang7_p3_b3_c5_ds7(self):
    # Dạng 7: Khôi phục giá trị cuối từ biểu đồ biểu diễn mức biến động theo từng kỳ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            v0 = randint(30, 70)
            d1 = random.choice([2.5, 3.5, 4.5, 5.5, 6.5])
            d2 = random.choice([1.5, 2.5, 3.5, 4.5])
            d3 = random.choice([4.5, 5.5, 6.5, 7.5])
            d4 = random.choice([2.0, 2.5, 3.0, 3.5, 4.0])
            v_end = v0 + d1 - d2 + d3 - d4
            kq_str = fmt_num(v_end)
            if len(kq_str) <= 4:
                break
        
        d1_s, d2_s, d3_s, d4_s = fmt_num(d1), fmt_num(d2), fmt_num(d3), fmt_num(d4)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,1.5) -- (5.5,1.5) node[below] {Kỳ};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.2) node[above] {Biến động};\n'
            '\\draw[line width=1pt] (1,1.5) -- (1,1.42) node[below] {Kỳ $1$};\n'
            '\\draw[line width=1pt] (2.2,1.5) -- (2.2,1.42) node[below] {Kỳ $2$};\n'
            '\\draw[line width=1pt] (3.4,1.5) -- (3.4,1.42) node[below] {Kỳ $3$};\n'
            '\\draw[line width=1pt] (4.6,1.5) -- (4.6,1.42) node[below] {Kỳ $4$};\n'
            '\\draw[line width=1pt] (1,2.4) -- (2.2,0.8) -- (3.4,2.8) -- (4.6,0.6);\n'
            '\\fill (1,2.4) circle (1pt) node[above] {$+%s$};\n'
            '\\fill (2.2,0.8) circle (1pt) node[below] {$-%s$};\n'
            '\\fill (3.4,2.8) circle (1pt) node[above] {$+%s$};\n'
            '\\fill (4.6,0.6) circle (1pt) node[below] {$-%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (d1_s, d2_s, d3_s, d4_s)
        )
        
        noidungcauhoi = (
            'Một biểu đồ đoạn thẳng biểu diễn mức thay đổi giá trị so với kỳ liền trước qua $4$ kỳ như hình vẽ: Kỳ $1$ tăng $%s$; Kỳ $2$ giảm $%s$; Kỳ $3$ tăng $%s$; Kỳ $4$ giảm $%s$.\n%s\n'
            'Biết giá trị ban đầu trước Kỳ $1$ là $%s$. Hỏi sau Kỳ $4$, giá trị đạt được là bao nhiêu?'
            % (d1_s, d2_s, d3_s, d4_s, tikz, v0)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Giá trị đạt được sau Kỳ $4$ bằng giá trị ban đầu cộng với tổng đại số các mức biến động qua $4$ kỳ:\\\\ '
            '$%s + %s - %s + %s - %s = %s$.\\\\ '
            'Vậy sau Kỳ $4$, giá trị đạt được là $%s$.'
            % (v0, d1_s, d2_s, d3_s, d4_s, kq_str, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
