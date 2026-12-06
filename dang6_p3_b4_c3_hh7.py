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

def bt_dang6_p3_b4_c3_hh7(self):
    # Dạng 6: Vận dụng tính chất hai góc trong cùng phía của hai đường thẳng song song trong hình thang
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # M + Q = 180 => (a1*x + b1) + (a2*x + b2) = 180
        x_val = random.choice([25, 30, 35, 40, 45, 50])
        a1, a2 = 2, 1
        # 3*x_val + b1 + b2 = 180
        tong_b = 180 - 3 * x_val
        b1 = random.randint(5, tong_b - 5)
        b2 = tong_b - b1
        goc_m = a1 * x_val + b1
        goc_q = a2 * x_val + b2

        k = random.choice([2, 3, 4])
        # N + P = 180 và N = k*P => (k+1)*P = 180
        goc_p = 180 // (k + 1)
        goc_n = k * goc_p
        hieu = goc_n - goc_m
        kq_str = str(hieu)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (Q) at (0,0);\n"
            "\\coordinate (P) at (5,0);\n"
            "\\coordinate (M) at (1.2,2.2);\n"
            "\\coordinate (N) at (3.6,2.2);\n"
            "\\draw[line width=1pt] (Q)--(P)--(N)--(M)--cycle;\n"
            "\\fill (M) circle (1pt) node[above left] {$M$};\n"
            "\\fill (N) circle (1pt) node[above right] {$N$};\n"
            "\\fill (P) circle (1pt) node[below right] {$P$};\n"
            "\\fill (Q) circle (1pt) node[below left] {$Q$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hình thang $MNPQ$ có hai đáy $MN$ và $PQ$ ($MN // PQ$). "
            "Biết $\\widehat{M} = %sx + %s^\\circ$, $\\widehat{Q} = x + %s^\\circ$ và $\\widehat{N} = %s\\widehat{P}$. "
            "Tính hiệu số đo góc $\\widehat{N} - \\widehat{M}$ (theo đơn vị độ).\n%s"
            % (a1, b1, b2, k, hinh_ve)
        )

        loigiai = (
            "Vì $MN // PQ$ nên hai góc trong cùng phía $\\widehat{M}$ và $\\widehat{Q}$ bù nhau, tức là:\\\\*"
            "$\\widehat{M} + \\widehat{Q} = 180^\\circ \\Rightarrow (%sx + %s^\\circ) + (x + %s^\\circ) = 180^\\circ \\Rightarrow 3x + %s^\\circ = 180^\\circ \\Rightarrow x = %s^\\circ$.\\\\*"
            "Suy ra $\\widehat{M} = %s \\cdot %s^\\circ + %s^\\circ = %s^\\circ$.\\\\*"
            "Tương tự, vì $MN // PQ$ nên hai góc trong cùng phía $\\widehat{N}$ và $\\widehat{P}$ bù nhau:\\\\*"
            "$\\widehat{N} + \\widehat{P} = 180^\\circ$. Thay $\\widehat{N} = %s\\widehat{P}$ ta được $(%s + 1)\\widehat{P} = 180^\\circ \\Rightarrow \\widehat{P} = %s^\\circ$.\\\\*"
            "Do đó $\\widehat{N} = %s \\cdot %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy $\\widehat{N} - \\widehat{M} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (a1, b1, b2, tong_b, x_val, a1, x_val, b1, goc_m, k, k, goc_p, k, goc_p, goc_n, goc_n, goc_m, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
