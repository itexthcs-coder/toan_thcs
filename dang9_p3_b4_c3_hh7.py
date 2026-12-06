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

def bt_dang9_p3_b4_c3_hh7(self):
    # Dạng 9: Vận dụng định lí hai góc đồng vị bằng nhau kết hợp tính chất góc kề bù
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([2, 3, 4])
        q = random.choice([1, 2, 3])
        # p*B1 - q*B2 = k, với B1 + B2 = 180 => (p + q)*B1 - 180*q = k
        b1 = random.choice([50, 60, 70, 75, 80, 100, 110, 120])
        b2 = 180 - b1
        k = p * b1 - q * b2
        kq_str = str(b1)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (2.8,2);\n"
            "\\coordinate (B) at (1.5,0);\n"
            "\\draw[line width=1pt] (0,2)--(5,2) node[right] {$a$};\n"
            "\\draw[line width=1pt] (0,0)--(5,0) node[right] {$b$};\n"
            "\\draw[line width=1pt] (0.7,-1.2)--(3.6,3.2) node[right] {$c$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[below right] {$B$};\n"
            "\\node at (3.25,2.25) {$1$};\n"
            "\\node at (1.95,0.25) {$1$};\n"
            "\\node at (1.05,0.25) {$2$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai đường thẳng song song $a$ và $b$. Một đường thẳng $c$ cắt $a$ tại $A$ và cắt $b$ tại $B$. "
            "Gọi $\\widehat{A_1}$ và $\\widehat{B_1}$ là một cặp góc đồng vị, $\\widehat{B_2}$ là góc kề bù với $\\widehat{B_1}$ (như hình vẽ). "
            "Biết $%s\\widehat{A_1} - %s\\widehat{B_2} = %s^\\circ$. Tính số đo góc $\\widehat{B_1}$ (theo đơn vị độ).\n%s"
            % (p, q, k, hinh_ve)
        )

        loigiai = (
            "Vì $a // b$ nên theo định lí tính chất của hai đường thẳng song song, hai góc đồng vị bằng nhau: $\\widehat{A_1} = \\widehat{B_1}$.\\\\*"
            "Vì $\\widehat{B_1}$ và $\\widehat{B_2}$ là hai góc kề bù nên $\\widehat{B_1} + \\widehat{B_2} = 180^\\circ \\Rightarrow \\widehat{B_2} = 180^\\circ - \\widehat{B_1}$.\\\\*"
            "Thay $\\widehat{A_1} = \\widehat{B_1}$ và $\\widehat{B_2} = 180^\\circ - \\widehat{B_1}$ vào hệ thức đã cho, ta được:\\\\*"
            "$%s\\widehat{B_1} - %s(180^\\circ - \\widehat{B_1}) = %s^\\circ \\Rightarrow (%s + %s)\\widehat{B_1} = %s^\\circ + %s^\\circ \\Rightarrow %s\\widehat{B_1} = %s^\\circ \\Rightarrow \\widehat{B_1} = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{B_1}$ bằng $%s^\\circ$."
            % (p, q, k, p, q, k, q * 180, p + q, k + q * 180, b1, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
