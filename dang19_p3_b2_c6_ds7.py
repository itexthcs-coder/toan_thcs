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

def bt_dang19_p3_b2_c6_ds7(self):
    # Dạng 19: Bài toán chuyển động trên cùng một quãng đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_cd = [
            ('1,2', 6, 5, Decimal('0.5')),
            ('1,25', 5, 4, Decimal('0.5')),
            ('1,5', 3, 2, Decimal('0.5')),
            ('1,2', 6, 5, Decimal('1.5'))
        ]
        ti_le_str, t2_tl, t1_tl, hieu_dec = random.choice(bo_cd)
        t1_dec = hieu_dec * t1_tl

        def fmt_dec(d):
            if d == d.to_integral_value():
                return str(int(d))
            return str(d.normalize()).replace('.', ',')

        hieu_str = fmt_dec(hieu_dec)
        kq_str = fmt_dec(t1_dec)

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (6,0);
\\draw[line width=1pt] (A)--(B);
\\draw[line width=1pt, ->] (0.5,0.35)--(2.2,0.35);
\\draw[line width=1pt, ->] (0.5,-0.35)--(1.7,-0.35);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\node[above] at (1.35,0.35) {$v_1$};
\\node[below] at (1.1,-0.35) {$v_2$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Hai ô tô cùng đi từ tỉnh $A$ đến tỉnh $B$. Vận tốc của xe thứ nhất bằng $%s$ lần vận tốc của xe thứ hai. Biết xe thứ nhất đến $B$ sớm hơn xe thứ hai $%s$ giờ. Tính thời gian đi hết quãng đường $AB$ của xe thứ nhất (đơn vị: giờ).\\\\
%s"""
                         % (ti_le_str, hieu_str, hinh_ve))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

        loigiai = ("""Gọi thời gian đi hết quãng đường $AB$ của xe thứ nhất và xe thứ hai lần lượt là $t_1, t_2$ (giờ, $t_1, t_2 > 0$).\\\\
Vì xe thứ nhất đến $B$ sớm hơn xe thứ hai $%s$ giờ nên $t_2 - t_1 = %s$.\\\\
Trên cùng một quãng đường $AB$, vận tốc và thời gian là hai đại lượng tỉ lệ nghịch nên tỉ số thời gian bằng nghịch đảo tỉ số vận tốc:\\\\
$\\frac{t_2}{t_1} = \\frac{v_1}{v_2} = %s = \\frac{%s}{%s}$, suy ra $\\frac{t_2}{%s} = \\frac{t_1}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\frac{t_2}{%s} = \\frac{t_1}{%s} = \\frac{t_2 - t_1}{%s - %s} = \\frac{%s}{1} = %s$.\\\\
Suy ra $t_1 = %s \\cdot %s = %s$ (giờ).\\\\
Vậy thời gian đi hết quãng đường $AB$ của xe thứ nhất là $%s$ giờ."""
                   % (hieu_str, hieu_str, ti_le_str, t2_tl, t1_tl, t2_tl, t1_tl,
                      t2_tl, t1_tl, t2_tl, t1_tl, hieu_str, hieu_str,
                      hieu_str, t1_tl, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
