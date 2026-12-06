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

def bt_dang9_p3_b3_c3_hh7(self):
    # Dạng 9: Vận dụng quan hệ từ vuông góc đến song song với hệ số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_tu_int = random.randint(105, 135)
        g_tu = Decimal(str(g_tu_int)) + Decimal('0.5')
        kq = Decimal('180') - g_tu
        g_tu_str = str(g_tu).replace('.', ',')
        kq_str = str(kq).replace('.', ',')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (a1) at (0,2.6);\n'
            '\\coordinate (a2) at (6.2,2.6);\n'
            '\\coordinate (b1) at (0,0.6);\n'
            '\\coordinate (b2) at (6.2,0.6);\n'
            '\\coordinate (c1) at (1.2,0);\n'
            '\\coordinate (c2) at (1.2,3.2);\n'
            '\\coordinate (d1) at (3.2,0);\n'
            '\\coordinate (d2) at (4.8,3.2);\n'
            '\\coordinate (M) at (intersection of a1--a2 and d1--d2);\n'
            '\\coordinate (N) at (intersection of b1--b2 and d1--d2);\n'
            '\\draw[line width=1pt] (a1)--(a2) (b1)--(b2) (c1)--(c2) (d1)--(d2);\n'
            '\\draw[line width=1pt] (1.2,2.4) -- (1.4,2.4) -- (1.4,2.6);\n'
            '\\draw[line width=1pt] (1.2,0.4) -- (1.4,0.4) -- (1.4,0.6);\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (N) circle (1pt) node[below right] {$N$};\n'
            '\\node[above] at (0.3,2.6) {$a$};\n'
            '\\node[below] at (0.3,0.6) {$b$};\n'
            '\\node[left] at (1.2,3.1) {$c$};\n'
            '\\node[right] at (4.8,3.1) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hình vẽ bên dưới có hai đường thẳng phân biệt $a$ và $b$ cùng vuông góc với đường thẳng $c$. '
            'Một đường thẳng $d$ cắt $a$ tại $M$ và cắt $b$ tại $N$ tạo thành góc tù có số đo bằng $%s^\\circ$. '
            'Tính số đo góc nhọn tạo bởi đường thẳng $d$ và đường thẳng $b$ (đơn vị: độ).\\\\'
            '%s'
            % (g_tu_str, hinh_ve)
        )

        loigiai = (
            'Vì hai đường thẳng phân biệt $a$ và $b$ cùng vuông góc với đường thẳng $c$ nên $a // b$.\\\\'
            'Đường thẳng $d$ cắt hai đường thẳng song song $a$ và $b$ lần lượt tại $M$ và $N$ nên góc tù tạo bởi $d$ và $b$ tại đỉnh $N$ bằng góc tù tạo bởi $d$ và $a$ tại đỉnh $M$ (hai góc đồng vị) và bằng $%s^\\circ$.\\\\'
            'Vì góc nhọn và góc tù cùng đỉnh $N$ tạo bởi đường thẳng $d$ và đường thẳng $b$ là hai góc kề bù nên số đo góc nhọn cần tìm là:\\\\'
            '$180^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vậy số đo góc nhọn tạo bởi $d$ và $b$ bằng $%s^\\circ$.'
            % (g_tu_str, g_tu_str, kq_str, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
