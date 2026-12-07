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

def bt_dang6_p3_b4_c4_hh7(self):
    # Dạng 6: Ba điểm trên đường tròn tâm O (cạnh huyền - cạnh góc vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ap_val = random.choice([3.5, 4, 4.5, 5])
        bm_val = random.choice([5, 5.5, 6, 6.5])
        cn_val = random.choice([3, 3.5, 4, 4.5])
        chu_vi = int(2 * (ap_val + bm_val + cn_val))
        
        ap_str = fmt_num(ap_val)
        bm_str = fmt_num(bm_val)
        cn_str = fmt_num(cn_val)
        ab_str = fmt_num(2 * ap_val)
        bc_str = fmt_num(2 * bm_val)
        ac_str = fmt_num(2 * cn_val)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (O) circle (2.2);\n'
            '\\coordinate (A) at (-0.8,2.05);\n'
            '\\coordinate (B) at (-2.0,-0.92);\n'
            '\\coordinate (C) at (2.0,-0.92);\n'
            '\\coordinate (M) at (0,-0.92);\n'
            '\\coordinate (N) at (0.6,0.56);\n'
            '\\coordinate (P) at (-1.4,0.56);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (O)--(A) (O)--(B) (O)--(C) (O)--(M) (O)--(N) (O)--(P);\n'
            '\\draw[line width=1pt] (0,-0.72)--(0.2,-0.72)--(0.2,-0.92);\n'
            '\\fill (O) circle (1pt) node[above right] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\fill (P) circle (1pt) node[left] {$P$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Cho ba điểm $A, B, C$ nằm trên đường tròn tâm $O$. Kẻ $OM \\perp BC$ tại $M$, $ON \\perp AC$ tại $N$, $OP \\perp AB$ tại $P$. '
            'Biết chu vi tam giác $ABC$ bằng $%s\\text{ cm}$, $AP = %s\\text{ cm}$ và $BM = %s\\text{ cm}$. '
            'Tính độ dài đoạn thẳng $CN$ (đơn vị: $\\text{cm}$).\n%s'
            % (chu_vi, ap_str, bm_str, tikz)
        )
        
        loigiai = (
            'Vì $A, B, C$ cùng nằm trên đường tròn tâm $O$ nên $OA = OB = OC$.\\\\\n'
            'Xét các cặp tam giác vuông bằng nhau theo trường hợp cạnh huyền - cạnh góc vuông:\\\\\n'
            '\\begin{tabular}{|l|l|l|}\n'
            '\\hline\n'
            'Cặp tam giác vuông & Cạnh huyền & Cạnh góc vuông chung \\\\\n'
            '\\hline\n'
            '$\\triangle OAP = \\triangle OBP$ & $OA = OB$ & $OP$ chung \\\\\n'
            '\\hline\n'
            '$\\triangle OBM = \\triangle OCM$ & $OB = OC$ & $OM$ chung \\\\\n'
            '\\hline\n'
            '$\\triangle OAN = \\triangle OCN$ & $OA = OC$ & $ON$ chung \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Suy ra $BP = AP = %s\\text{ cm} \\Rightarrow AB = 2AP = %s\\text{ cm}$; $CM = BM = %s\\text{ cm} \\Rightarrow BC = 2BM = %s\\text{ cm}$.\\\\\n'
            'Do đó $AC = %s - %s - %s = %s\\text{ cm}$. Vậy $CN = AN = \\dfrac{AC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.'
            % (ap_str, ab_str, bm_str, bc_str, chu_vi, ab_str, bc_str, ac_str, ac_str, cn_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % cn_str
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
