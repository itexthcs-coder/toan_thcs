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

def bt_dang12_p3_b3_c3_hh7(self):
    # Dạng 12: Đường gấp khúc nhiều đoạn (hình chữ chi) giữa hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gA = random.randint(25, 38)
        gM_phu = random.randint(35, 50)
        gM = gA + gM_phu
        kq = random.randint(24, 42)
        gN = gM_phu + kq
        kq_str = str(kq)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (x) at (0,3.2);\n'
            '\\coordinate (x1) at (6.5,3.2);\n'
            '\\coordinate (y) at (0,0);\n'
            '\\coordinate (y1) at (6.5,0);\n'
            '\\coordinate (A) at (4.2,3.2);\n'
            '\\coordinate (M) at (2.4,2.1);\n'
            '\\coordinate (N) at (4.5,1.1);\n'
            '\\coordinate (B) at (2.7,0);\n'
            '\\draw[line width=1pt] (x)--(x1) (y)--(y1) (A)--(M)--(N)--(B);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\node[above] at (0.3,3.2) {$x$};\n'
            '\\node[above] at (6.2,3.2) {$x\x27$};\n'
            '\\node[below] at (0.3,0) {$y$};\n'
            '\\node[below] at (6.2,0) {$y\x27$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $xx\x27 // yy\x27$. Đường gấp khúc $AMNB$ nối điểm $A \\in xx\x27$ và $B \\in yy\x27$ như hình vẽ, '
            'biết $\\widehat{xAM} = %s^\\circ$, $\\widehat{AMN} = %s^\\circ$ và $\\widehat{MNB} = %s^\\circ$. '
            'Tính số đo góc nhọn $\\widehat{y\x27BN}$ (đơn vị: độ).\\\\'
            '%s'
            % (gA, gM, gN, hinh_ve)
        )

        loigiai = (
            'Qua $M$ kẻ tia $Mz // Ax$ (nằm trong góc $\\widehat{AMN}$) và qua $N$ kẻ tia $Nt // By\x27$ (nằm trong góc $\\widehat{MNB}$).\\\\'
            'Vì $Mz // xx\x27$ nên $\\widehat{zMA} = \\widehat{xAM} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Suy ra $\\widehat{zMN} = \\widehat{AMN} - \\widehat{zMA} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vì $Mz // xx\x27$, $Nt // yy\x27$ và $xx\x27 // yy\x27$ nên $Mz // Nt$.\\\\'
            'Do đó $\\widehat{tNM} = \\widehat{zMN} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Suy ra $\\widehat{tNB} = \\widehat{MNB} - \\widehat{tNM} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\'
            'Vì $Nt // yy\x27$ nên $\\widehat{y\x27BN} = \\widehat{tNB} = %s^\\circ$ (hai góc so le trong).\\\\'
            'Vậy số đo góc $\\widehat{y\x27BN}$ bằng $%s^\\circ$.'
            % (gA, gM, gA, gM_phu, gM_phu, gN, gM_phu, kq_str, kq_str, kq_str)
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
