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

def bt_dang19_p4_b2_c6_ds7(self):
    # Dạng 19: Bài toán thực tế - Chuyển động đều trên cùng quãng đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_v = [
            (4, 5, 6),
            (3, 4, 6),
            (2, 3, 4),
            (3, 5, 6)
        ]
        v1, v2, v3 = random.choice(bo_v)
        bcnn = math.lcm(v1, v2, v3)
        m1, m2, m3 = bcnn // v1, bcnn // v2, bcnn // v3
        k_num = random.choice([1, 2])
        t1_f = Fraction(m1 * k_num, 2)
        t2_f = Fraction(m2 * k_num, 2)
        t3_f = Fraction(m3 * k_num, 2)
        hieu_f = t1_f - t3_f
        k_f = Fraction(k_num, 2)

        def fmt_f(fr):
            if fr.denominator == 1:
                return str(fr.numerator)
            return str(float(fr)).replace('.', ',')

        s_t1, s_t2, s_t3 = fmt_f(t1_f), fmt_f(t2_f), fmt_f(t3_f)
        s_hieu, s_k = fmt_f(hieu_f), fmt_f(k_f)

        tikz = ("""\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (5,0);
\\draw[line width=1pt, ->] (A)--(B);
\\fill (A) circle (1pt) node[below] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\node[above] at (2.5,0.1) {Quãng đường $AB$};
\\end{tikzpicture}
\\end{center}""")

        noidungcauhoi = ("""Ba ô tô cùng đi từ tỉnh $A$ đến tỉnh $B$. Vận tốc của ô tô thứ nhất, ô tô thứ hai và ô tô thứ ba lần lượt tỉ lệ với $%s : %s : %s$. Biết thời gian ô tô thứ nhất đi từ $A$ đến $B$ nhiều hơn thời gian ô tô thứ ba đi là $%s$ giờ. Tính thời gian mỗi ô tô đi hết quãng đường $AB$.\\\\
%s"""
                         % (v1, v2, v3, s_hieu, tikz))

        loigiai = ("""Gọi thời gian của ô tô thứ nhất, ô tô thứ hai và ô tô thứ ba đi hết quãng đường $AB$ lần lượt là $t_1, t_2, t_3$ (giờ, $t_1, t_2, t_3 > 0$).\\\\
Vì vận tốc của ba ô tô lần lượt tỉ lệ với $%s : %s : %s$ và trên cùng một quãng đường thì vận tốc và thời gian là hai đại lượng tỉ lệ nghịch nên ta có:
$$%st_1 = %st_2 = %st_3.$$
Chia cả ba vế cho $BCNN(%s, %s, %s) = %s$, ta được: $\\frac{t_1}{%s} = \\frac{t_2}{%s} = \\frac{t_3}{%s}$.\\\\
Theo đề bài, thời gian ô tô thứ nhất đi nhiều hơn ô tô thứ ba là $%s$ giờ nên $t_1 - t_3 = %s$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:
$$\\frac{t_1}{%s} = \\frac{t_2}{%s} = \\frac{t_3}{%s} = \\frac{t_1 - t_3}{%s - %s} = \\frac{%s}{%s} = %s.$$
Suy ra $t_1 = %s \\cdot %s = %s$ (giờ); $t_2 = %s \\cdot %s = %s$ (giờ); $t_3 = %s \\cdot %s = %s$ (giờ).\\\\
Vậy thời gian ba ô tô đi hết quãng đường $AB$ lần lượt là $%s$ giờ, $%s$ giờ và $%s$ giờ."""
                   % (v1, v2, v3, v1, v2, v3,
                      v1, v2, v3, bcnn, m1, m2, m3,
                      s_hieu, s_hieu,
                      m1, m2, m3, m1, m3, s_hieu, m1 - m3, s_k,
                      s_k, m1, s_t1, s_k, m2, s_t2, s_k, m3, s_t3,
                      s_t1, s_t2, s_t3))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
