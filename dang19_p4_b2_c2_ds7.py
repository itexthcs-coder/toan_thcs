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

def bt_dang19_p4_b2_c2_ds7(self):
    # Dạng 19: Tính chiều dài thang cứu hỏa dựa vào chiều cao h và khoảng cách chân thang d
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        h = random.choice([8, 9, 10, 12, 14])
        d_int = random.choice([25, 30, 35, 40, 45])
        d_dec = Decimal(d_int) / Decimal(10)
        d_str = str(d_dec).replace('.', ',')
        
        d_sq = d_dec * d_dec
        d_sq_str = str(d_sq).replace('.', ',')
        
        l_sq = Decimal(h * h) + d_sq
        l_sq_str = str(l_sq).replace('.', ',')
        
        l_exact = Decimal(str(math.sqrt(float(l_sq))))
        l_round = str(l_exact.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\coordinate (C) at (0,3.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\node[left] at (0,1.6) {$%s\\text{ m}$};\n'
            '\\node[below] at (1.1,0) {$%s\\text{ m}$};\n'
            '\\node[above right] at (1.1,1.6) {$x$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (h, d_str)
        
        noidungcauhoi = ('''Để đảm bảo an toàn khi tiếp cận cửa sổ tầng $3$ (vị trí $C$) của một tòa nhà ở độ cao $AC = %s\\text{ m}$ so với mặt đất, chân thang cứu hỏa (vị trí $B$) phải đặt cách chân tường (vị trí $A$) một khoảng $AB = %s\\text{ m}$. Hỏi chiếc thang cứu hỏa $BC$ cần có chiều dài tối thiểu bao nhiêu mét để vươn tới cửa sổ đó (làm tròn kết quả với độ chính xác $0,05$)?%s''' % (
            h, d_str, tikz_hinh
        ))
        
        loigiai = ('''Gọi chiều dài tối thiểu của chiếc thang cứu hỏa $BC$ là $x$ (m) ($x > 0$).\\
Bức tường thẳng đứng $AC$, mặt đất nằm ngang $AB$ và chiếc thang $BC$ tạo thành tam giác $ABC$ vuông tại $A$ có cạnh huyền $BC = x$, hai cạnh góc vuông $AC = %s\\text{ m}$ và $AB = %s\\text{ m}$.\\
Ta có bình phương chiều dài của chiếc thang là:
$$x^2 = %s^2 + (%s)^2 = %s + %s = %s$$
Suy ra:
$$x = \\sqrt{%s} \\text{ (m)}$$
Sử dụng máy tính cầm tay và làm tròn với độ chính xác $0,05$ (làm tròn đến hàng phần mười), ta được:
$$x \\approx %s \\text{ (m)}$$
Vậy chiếc thang cứu hỏa cần có chiều dài tối thiểu khoảng $%s\\text{ m}$.''' % (
            h, d_str,
            h, d_str, h * h, d_sq_str, l_sq_str,
            l_sq_str,
            l_round,
            l_round
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
