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

def bt_dang2_p3_b3_c5_ds7(self):
    # Dạng 2: Tính giá trị tại điểm cuối qua các tỉ lệ phần trăm tăng, giảm liên tiếp
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            val_A = random.choice([20, 25, 30, 40, 50, 60, 80])
            p_tang = random.choice([10, 15, 20, 25, 30, 35, 40, 50])
            p_giam = random.choice([10, 15, 20, 25, 30, 40])
            val_B = Decimal(val_A) * (Decimal(100 + p_tang) / Decimal(100))
            val_C = val_B * (Decimal(100 - p_giam) / Decimal(100))
            kq_str = fmt_num(float(val_C))
            if len(kq_str) <= 4 and float(val_C) < 9999:
                break
        
        val_B_str = fmt_num(float(val_B))
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Điểm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.5) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$A$};\n'
            '\\draw[line width=1pt] (2.8,0) -- (2.8,-0.08) node[below] {$B$};\n'
            '\\draw[line width=1pt] (4.6,0) -- (4.6,-0.08) node[below] {$C$};\n'
            '\\draw[line width=1pt] (1,1.6) -- (2.8,2.9) -- (4.6,2.1);\n'
            '\\fill (1,1.6) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (2.8,2.9) circle (1pt) node[above] {$B$};\n'
            '\\fill (4.6,2.1) circle (1pt) node[above right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % val_A
        )
        
        noidungcauhoi = (
            'Trên một biểu đồ đoạn thẳng, giá trị tại điểm $A$ là $%s$. Từ điểm $A$ sang điểm $B$, đoạn thẳng đi lên biểu thị mức tăng $%s\\%%$ so với điểm $A$. Từ điểm $B$ sang điểm $C$, đoạn thẳng đi xuống biểu thị mức giảm $%s\\%%$ so với điểm $B$ (minh họa như hình vẽ).\n%s\n'
            'Tìm giá trị tại điểm $C$.'
            % (val_A, p_tang, p_giam, tikz)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        hs_tang = fmt_num(1 + p_tang / 100)
        hs_giam = fmt_num(1 - p_giam / 100)
        loigiai = (
            'Giá trị tại điểm $B$ sau khi tăng $%s\\%%$ so với điểm $A$ là:\\\\ '
            '$%s \\cdot (100\\%% + %s\\%%) = %s \\cdot %s = %s$.\\\\ '
            'Giá trị tại điểm $C$ sau khi giảm $%s\\%%$ so với điểm $B$ là:\\\\ '
            '$%s \\cdot (100\\%% - %s\\%%) = %s \\cdot %s = %s$.\\\\ '
            'Vậy giá trị tại điểm $C$ là $%s$.'
            % (p_tang, val_A, p_tang, val_A, hs_tang, val_B_str,
               p_giam, val_B_str, p_giam, val_B_str, hs_giam, kq_str, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
