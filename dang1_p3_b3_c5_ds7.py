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

def bt_dang1_p3_b3_c5_ds7(self):
    # Dạng 1: Tìm số liệu ẩn trên biểu đồ khi biết giá trị trung bình cộng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            y1 = randint(10, 22)
            y2 = randint(14, 28)
            y4 = randint(18, 34)
            y5 = randint(12, 26)
            tb = randint(18, 28)
            tong = tb * 5
            x_val = tong - (y1 + y2 + y4 + y5)
            if 10 <= x_val <= 36 and x_val not in (y1, y2, y4, y5):
                break
        
        max_y = max(y1, y2, x_val, y4, y5)
        y_top = ((max_y // 10) + 1) * 10
        scale_y = 3.5 / y_top
        
        p1 = round(y1 * scale_y, 3)
        p2 = round(y2 * scale_y, 3)
        p3 = round(x_val * scale_y, 3)
        p4 = round(y4 * scale_y, 3)
        p5 = round(y5 * scale_y, 3)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (6.2,0) node[below] {Mốc};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,4.0) node[above] {Giá trị $y$};\n'
            '\\foreach \\x/\\lbl in {1/1, 2/2, 3/3, 4/4, 5/5}{\n'
            '    \\draw[line width=1pt] (\\x,0) -- (\\x,-0.08) node[below] {$\\lbl$};\n'
            '    \\draw[line width=1pt, dashed] (\\x,0) -- (\\x,3.6);\n'
            '}\n'
            '\\draw[line width=1pt] (1,%s) -- (2,%s) -- (3,%s) -- (4,%s) -- (5,%s);\n'
            '\\fill (1,%s) circle (1pt) node[above] {$%s$};\n'
            '\\fill (2,%s) circle (1pt) node[above] {$%s$};\n'
            '\\fill (3,%s) circle (1pt) node[above] {$x$};\n'
            '\\fill (4,%s) circle (1pt) node[above] {$%s$};\n'
            '\\fill (5,%s) circle (1pt) node[above] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (p1, p2, p3, p4, p5, p1, y1, p2, y2, p3, p4, y4, p5, y5)
        )
        
        kq_str = fmt_num(x_val)
        noidungcauhoi = (
            'Một biểu đồ đoạn thẳng biểu diễn giá trị của đại lượng $y$ tại $5$ mốc thời gian liên tiếp như hình vẽ dưới đây:\n%s\n'
            'Biết giá trị trung bình cộng của đại lượng $y$ qua $5$ mốc thời gian đó bằng $%s$. Tìm giá trị của $x$.'
            % (tikz, tb)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        tong_4 = y1 + y2 + y4 + y5
        loigiai = (
            'Tổng giá trị của đại lượng $y$ qua $5$ mốc thời gian là:\\\\ '
            '$%s \\cdot 5 = %s$.\\\\ '
            'Theo biểu đồ đoạn thẳng, ta có phương trình:\\\\ '
            '$%s + %s + x + %s + %s = %s$\\\\ '
            '$%s + x = %s$\\\\ '
            '$x = %s - %s = %s$.\\\\ '
            'Vậy giá trị cần tìm là $x = %s$.'
            % (tb, tong, y1, y2, y4, y5, tong, tong_4, tong, tong, tong_4, kq_str, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
