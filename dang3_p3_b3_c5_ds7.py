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

def bt_dang3_p3_b3_c5_ds7(self):
    # Dạng 3: Nội suy tuyến tính tìm giá trị tại thời điểm trung gian trên đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            t1 = randint(1, 3)
            dt = random.choice([2, 4, 5])
            t2 = t1 + dt
            rate = random.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5])
            y1 = randint(8, 20)
            y2 = y1 + dt * rate
            t_mid = t1 + random.choice([0.5, 1.5, 2.5, 3.5])
            if t_mid < t2:
                y_mid = y1 + rate * (t_mid - t1)
                kq_str = fmt_num(y_mid)
                if len(kq_str) <= 4 and y2 == int(y2):
                    y2 = int(y2)
                    break
        
        t_mid_str = fmt_num(t_mid)
        rate_str = fmt_num(rate)
        dt_mid_str = fmt_num(t_mid - t1)
        x_mid_coord = 1 + 3.5 * ((t_mid - t1) / dt)
        y_mid_coord = 1.2 + 2.0 * ((t_mid - t1) / dt)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {$t$};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.8) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (%s,0) -- (%s,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.5,0) -- (4.5,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (1,1.2) -- (0,1.2) node[left] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (4.5,3.2) -- (0,3.2) node[left] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (%s,0) -- (%s,%s) -- (0,%s) node[left] {$?$};\n'
            '\\draw[line width=1pt] (1,1.2) -- (4.5,3.2);\n'
            '\\fill (1,1.2) circle (1pt);\n'
            '\\fill (%s,%s) circle (1pt);\n'
            '\\fill (4.5,3.2) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (t1, round(x_mid_coord, 2), round(x_mid_coord, 2), t_mid_str, t2,
               y1, y2, round(x_mid_coord, 2), round(x_mid_coord, 2), round(y_mid_coord, 2), round(y_mid_coord, 2),
               round(x_mid_coord, 2), round(y_mid_coord, 2))
        )
        
        noidungcauhoi = (
            'Trên biểu đồ đoạn thẳng, điểm biểu diễn tại mốc thời gian $t = %s$ có giá trị $%s$ và điểm biểu diễn tại mốc thời gian $t = %s$ có giá trị $%s$ (như hình vẽ).\n%s\n'
            'Nếu đại lượng thay đổi đều dọc theo đoạn thẳng nối hai điểm này thì tại mốc $t = %s$, giá trị của đại lượng bằng bao nhiêu?'
            % (t1, y1, t2, y2, tikz, t_mid_str)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Tốc độ tăng của đại lượng trên mỗi đơn vị thời gian từ mốc $t = %s$ đến $t = %s$ là:\\\\ '
            '$\\dfrac{%s - %s}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\ '
            'Tại mốc thời gian $t = %s$, giá trị của đại lượng là:\\\\ '
            '$%s + %s \\cdot (%s - %s) = %s + %s \\cdot %s = %s$.'
            % (t1, t2, y2, y1, t2, t1, y2 - y1, dt, rate_str,
               t_mid_str, y1, rate_str, t_mid_str, t1, y1, rate_str, dt_mid_str, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
