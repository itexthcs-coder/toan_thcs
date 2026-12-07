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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang8_p3_b3_c4_hh7(self):
    # Dạng 8: Vận dụng c.g.c và trừ đoạn thẳng để tính chu vi tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ab = random.randint(5, 8)
        ac = random.randint(ab + 2, ab + 6)
        cd = ac - ab
        bm_val = Decimal(random.randint(35, 65)) / Decimal(10)
        am_val = Decimal(random.randint(45, 75)) / Decimal(10)
        cv_abm = Decimal(ab) + bm_val + am_val
        cv_cdm = Decimal(cd) + bm_val + am_val
        
        cv_abm_str = str(cv_abm).replace('.', ',')
        bm_am_str = str(bm_val + am_val).replace('.', ',')
        kq_str = str(cv_cdm).replace('.', ',')
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (B) at (-1.5,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (D) at (1.5,1.16);\n'
            '\\coordinate (M) at (0.2,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(M)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho $\\triangle ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = AB$. Tia phân giác của góc $\\widehat{A}$ cắt $BC$ tại $M$. Biết chu vi $\\triangle ABM$ bằng $%s\\text{ cm}$ và $CM = AM$, tính chu vi $\\triangle CDM$ (theo đơn vị cm).%s'''
            % (ab, ac, cv_abm_str, tikz_hinh)
        )
        
        loigiai = (
            '''Vì $AM$ là tia phân giác của góc $\\widehat{BAC}$ nên $\\widehat{BAM} = \\widehat{DAM}$.\\\\
            Xét $\\triangle ABM$ và $\\triangle ADM$ có:\\\\
            $AB = AD$ (theo giả thiết);\\\\
            $\\widehat{BAM} = \\widehat{DAM}$ (chứng minh trên);\\\\
            $AM$ là cạnh chung.\\\\
            Do đó $\\triangle ABM = \\triangle ADM$ (c.g.c).\\\\
            Suy ra $DM = BM$ (hai cạnh tương ứng).\\\\
            Ta có $CD = AC - AD = %s - %s = %s\\text{ (cm)}$.\\\\
            Chu vi $\\triangle ABM$ là $AB + BM + AM = %s\\text{ cm}$, suy ra:\\\\
            $BM + AM = %s - %s = %s\\text{ (cm)}$.\\\\
            Vì $DM = BM$ và $CM = AM$ nên chu vi $\\triangle CDM$ là:\\\\
            $CD + DM + CM = CD + BM + AM = %s + %s = %s\\text{ (cm)}$.'''
            % (ac, ab, cd, cv_abm_str, cv_abm_str, ab, bm_am_str, cd, bm_am_str, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
