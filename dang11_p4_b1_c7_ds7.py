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
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        return str(round(val, 6)).replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def bt_dang11_p4_b1_c7_ds7(self):
    # Dạng 11: Lập biểu thức biểu thị quy luật của một dãy số cách đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        d = random.choice([3, 4, 5, 6, 7])
        u1 = random.randint(1, 6)
        u2 = u1 + d
        u3 = u1 + 2 * d
        u4 = u1 + 3 * d
        n_target = random.choice([50, 80, 100, 120, 150, 200])
        
        diff = u1 - d
        if diff > 0:
            expr_n = '%sn + %s' % (d, diff)
            calc_str = '%s \\cdot %s + %s' % (d, n_target, diff)
        elif diff < 0:
            expr_n = '%sn - %s' % (d, abs(diff))
            calc_str = '%s \\cdot %s - %s' % (d, n_target, abs(diff))
        else:
            expr_n = '%sn' % d
            calc_str = '%s \\cdot %s' % (d, n_target)
            
        ans = d * n_target + diff
        
        tab_str = ('\\begin{center}\n'
                   '\\begin{tabular}{|c|c|c|c|c|c|}\n'
                   '\\hline\n'
                   '\\textbf{Vị trí ($n$)} & $1$ & $2$ & $3$ & $4$ & $\\dots$ \\\\ \n'
                   '\\hline\n'
                   '\\textbf{Số hạng} & $%s$ & $%s$ & $%s$ & $%s$ & $\\dots$ \\\\ \n'
                   '\\hline\n'
                   '\\end{tabular}\n'
                   '\\end{center}' % (u1, u2, u3, u4))
                   
        noidungcauhoi = ('Xét dãy số cách đều được cho trong bảng dưới đây:%s'
                         'a) Viết biểu thức đại số biểu thị số hạng thứ $n$ của dãy số trên (với $n \\in \\mathbb{N}^*$).\\\\ '
                         'b) Sử dụng biểu thức ở câu a, hãy tìm số hạng thứ $%s$ của dãy.'
                         % (tab_str, n_target))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Ta thấy quy luật của các số hạng trong dãy như sau:\\\\ '
                   'Số hạng thứ $1$ ($n = 1$): $%s = %s \\cdot 1 %s %s$.\\\\ '
                   'Số hạng thứ $2$ ($n = 2$): $%s = %s \\cdot 2 %s %s$.\\\\ '
                   'Số hạng thứ $3$ ($n = 3$): $%s = %s \\cdot 3 %s %s$.\\\\ '
                   'Số hạng thứ $4$ ($n = 4$): $%s = %s \\cdot 4 %s %s$.\\\\ '
                   'Tổng quát, biểu thức đại số biểu thị số hạng thứ $n$ của dãy là: $%s$.\n'
                   '\\item Thay $n = %s$ vào biểu thức $%s$, ta được số hạng thứ $%s$ của dãy là:\\\\ '
                   '$%s = %s$.\n'
                   '\\end{enumEX}'
                   % (u1, d, '+' if diff >= 0 else '-', abs(diff),
                      u2, d, '+' if diff >= 0 else '-', abs(diff),
                      u3, d, '+' if diff >= 0 else '-', abs(diff),
                      u4, d, '+' if diff >= 0 else '-', abs(diff),
                      expr_n, n_target, expr_n, n_target, calc_str, ans))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
