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
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang1_p3_b4_c4_hh7(self):
    # Dạng 1: Tia phân giác và khoảng cách đến hai cạnh của góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_xoy = random.choice([50, 60, 70, 80])
        goc_nua = goc_xoy // 2
        ma_val = random.choice([4.5, 5.5, 6.5, 7.5, 8.5, 6, 7, 8, 9])
        tong_mamb = ma_val * 2
        om_val = ma_val * 2
        
        tong_str = fmt_num(tong_mamb)
        ma_str = fmt_num(ma_val)
        om_str = fmt_num(om_val)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (5,0);\n'
            '\\coordinate (Y) at (2.8,3.6);\n'
            '\\coordinate (Z) at (4.8,2.3);\n'
            '\\coordinate (M) at (3.6,1.725);\n'
            '\\coordinate (A) at (3.6,0);\n'
            '\\coordinate (B) at (2.25,2.89);\n'
            '\\draw[line width=1pt, ->] (O)--(X) node[below] {$x$};\n'
            '\\draw[line width=1pt, ->] (O)--(Y) node[above] {$y$};\n'
            '\\draw[line width=1pt, ->] (O)--(Z) node[right] {$z$};\n'
            '\\draw[line width=1pt] (M)--(A) (M)--(B);\n'
            '\\draw[line width=1pt] (3.6,0.25)--(3.35,0.25)--(3.35,0);\n'
            '\\draw[line width=1pt] (2.4,2.7)--(2.6,2.85)--(2.45,3.04);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Cho góc $\\widehat{xOy} = %s^\\circ$, tia $Oz$ là tia phân giác của góc $\\widehat{xOy}$. '
            'Lấy điểm $M$ thuộc tia $Oz$, kẻ $MA \\perp Ox$ tại $A$ và $MB \\perp Oy$ tại $B$. '
            'Biết tổng $MA + MB = %s\\text{ cm}$ và $OM = 2MA$. Tính độ dài đoạn thẳng $OM$ (đơn vị: $\\text{cm}$).\n%s'
            % (goc_xoy, tong_str, tikz)
        )
        
        loigiai = (
            'Vì tia $Oz$ là tia phân giác của góc $\\widehat{xOy}$ nên $\\widehat{AOM} = \\widehat{BOM} = \\dfrac{\\widehat{xOy}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\\n'
            'Xét hai tam giác vuông $\\triangle OMA$ (vuông tại $A$) và $\\triangle OMB$ (vuông tại $B$) có:\\\\\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            'Cạnh huyền & $OM$ là cạnh chung \\\\\n'
            '\\hline\n'
            'Góc nhọn & $\\widehat{AOM} = \\widehat{BOM} = %s^\\circ$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\triangle OMA = \\triangle OMB$ (cạnh huyền - góc nhọn).\\\\\n'
            'Suy ra $MA = MB$ (hai cạnh tương ứng).\\\\\n'
            'Mà $MA + MB = %s\\text{ cm}$ nên $2MA = %s\\text{ cm}$, suy ra $MA = %s\\text{ cm}$.\\\\\n'
            'Vậy $OM = 2MA = 2 \\cdot %s = %s\\text{ cm}$.'
            % (goc_xoy, goc_nua, goc_nua, tong_str, tong_str, ma_str, ma_str, om_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % om_str
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
