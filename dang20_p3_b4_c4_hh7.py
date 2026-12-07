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

def bt_dang20_p3_b4_c4_hh7(self):
    # Dạng 20: Khung diều sáo đối xứng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = random.choice([(36, 77, 85), (28, 45, 53), (33, 56, 65), (39, 80, 89), (20, 99, 101)])
        ab_val, bc_val, ac_val = bo_ba
        tong_cv = 2 * (ab_val + bc_val + ac_val)
        nua_tong = ab_val + bc_val + ac_val
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (B) at (1.5,1.8);\n'
            '\\coordinate (D) at (1.5,-1.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
            '\\draw[line width=1pt] (1.34,1.67)--(1.47,1.51)--(1.63,1.64);\n'
            '\\draw[line width=1pt] (1.34,-1.67)--(1.47,-1.51)--(1.63,-1.64);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Một khung diều hình tứ giác $ABCD$ có trục chính $AC$ dài $%s\\text{ cm}$ làm thanh tre xương sống. '
            'Hai nan tre phụ $AB$ và $AD$ được uốn sao cho $AB \\perp BC$, $AD \\perp CD$ và $AB = AD = %s\\text{ cm}$. '
            'Biết tổng chu vi của hai phần cánh diều $\\triangle ABC$ và $\\triangle ADC$ bằng $%s\\text{ cm}$. '
            'Tính độ dài cạnh $BC$ của khung diều (đơn vị: $\\text{cm}$).\n%s'
            % (ac_val, ab_val, tong_cv, tikz)
        )
        
        loigiai = (
            'Xét hai tam giác vuông $\\triangle ABC$ (vuông tại $B$) và $\\triangle ADC$ (vuông tại $D$) có:\\\\\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            'Cạnh huyền & $AC$ là cạnh chung \\\\\n'
            '\\hline\n'
            'Cạnh góc vuông & $AB = AD = %s\\text{ cm}$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\triangle ABC = \\triangle ADC$ (cạnh huyền - cạnh góc vuông), suy ra $BC = DC$ (hai cạnh tương ứng).\\\\\n'
            'Vì $AB = AD$, $BC = DC$ và $AC$ chung nên chu vi hai tam giác $\\triangle ABC$ và $\\triangle ADC$ bằng nhau.\\\\\n'
            'Suy ra chu vi tam giác $ABC$ là: $AB + BC + AC = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\\n'
            'Vậy độ dài cạnh $BC$ là: $BC = %s - %s - %s = %s\\text{ cm}$.'
            % (ab_val, tong_cv, nua_tong, nua_tong, ab_val, ac_val, bc_val)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % bc_val
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
