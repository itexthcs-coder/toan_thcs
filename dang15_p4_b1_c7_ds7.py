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

def bt_dang15_p4_b1_c7_ds7(self):
    # Dạng 15: Lập biểu thức biểu thị diện tích hình thoi có ràng buộc kích thước
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        tu, mau = random.choice([(3, 4), (2, 5), (3, 5), (4, 5)])
        d_val = mau * random.choice([2, 3, 4])
        
        s_tu = tu
        s_mau = 2 * mau
        g = math.gcd(s_tu, s_mau)
        s_tu //= g
        s_mau //= g
        
        ans = (s_tu * (d_val ** 2)) // s_mau
        
        tikz = ('\\begin{center}\n'
                '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
                '\\coordinate (A) at (0,0);\n'
                '\\coordinate (B) at (2.5,-1.5);\n'
                '\\coordinate (C) at (5,0);\n'
                '\\coordinate (D) at (2.5,1.5);\n'
                '\\coordinate (O) at (2.5,0);\n'
                '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
                '\\draw[line width=1pt, dashed] (A)--(C) (B)--(D);\n'
                '\\fill (A) circle (1pt) node[left] {$A$};\n'
                '\\fill (B) circle (1pt) node[below] {$B$};\n'
                '\\fill (C) circle (1pt) node[right] {$C$};\n'
                '\\fill (D) circle (1pt) node[above] {$D$};\n'
                '\\fill (O) circle (1pt);\n'
                '\\end{tikzpicture}\n'
                '\\end{center}')
                
        noidungcauhoi = ('Một hình thoi $ABCD$ có độ dài đường chéo $AC = d\\text{ (cm)}$, độ dài đường chéo $BD$ bằng $\\dfrac{%s}{%s}$ độ dài đường chéo $AC$ (như hình vẽ).%s'
                         'a) Viết biểu thức đại số biểu thị diện tích của hình thoi $ABCD$ theo $d$.\\\\ '
                         'b) Tính diện tích của hình thoi đó khi $d = %s\\text{ cm}$.'
                         % (tu, mau, tikz, d_val))
                         
        loigiai = ('\\begin{enumEX}[a)]{1}\n'
                   '\\item Độ dài đường chéo $BD$ của hình thoi là: $\\dfrac{%s}{%s}d\\text{ (cm)}$.\\\\ '
                   'Diện tích hình thoi bằng nửa tích độ dài hai đường chéo nên biểu thức đại số biểu thị diện tích hình thoi $ABCD$ là:\\\\ '
                   '$S = \\dfrac{1}{2} \\cdot d \\cdot \\dfrac{%s}{%s}d = \\dfrac{%s}{%s}d^2\\text{ (cm}^2\\text{)}$.\n'
                   '\\item Thay $d = %s$ vào biểu thức $S = \\dfrac{%s}{%s}d^2$, ta được:\\\\ '
                   '$S = \\dfrac{%s}{%s} \\cdot %s^2 = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\ '
                   'Vậy diện tích hình thoi $ABCD$ là $%s\\text{ cm}^2$.\n'
                   '\\end{enumEX}'
                   % (tu, mau, tu, mau, s_tu, s_mau,
                      d_val, s_tu, s_mau, s_tu, s_mau, d_val, s_tu, s_mau, d_val**2, ans, ans))
                      
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
