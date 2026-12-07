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

def bt_dang9_p4_b4_c4_hh7(self):
    # Dạng 9: Cạnh huyền - cạnh góc vuông suy ra góc nhọn bằng nhau và đường trung trực
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.randint(4, 8)
        bm = random.randint(2, 5)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (B) at (1.8,2.4);\n'
            '\\coordinate (D) at (1.8,-2.4);\n'
            '\\coordinate (M) at (0.2,3.6);\n'
            '\\coordinate (N) at (0.2,-3.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (B)--(M) (D)--(N) (A)--(M) (A)--(N);\n'
            '\\draw[line width=1pt, dashed] (A)--(C) (M)--(N);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tứ giác $ABCD$ có $\\widehat{B} = \\widehat{D} = 90^\\circ$ và $AB = AD = %s\\text{ cm}$. '
            'Trên tia đối của tia $CB$ lấy điểm $M$, trên tia đối của tia $CD$ lấy điểm $N$ sao cho $BM = DN = %s\\text{ cm}$.\\* '
            'a) Chứng minh $\\Delta ABC = \\Delta ADC$ và $AC$ là tia phân giác của $\\widehat{BCD}$.\\* '
            'b) Chứng minh $\\Delta ABM = \\Delta ADN$ và $AC$ là đường trung trực của đoạn thẳng $MN$.'
            '%s'
            % (ab, bm, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ABC$ và $\\Delta ADC$ & $\\widehat{ABC} = \\widehat{ADC} = 90^\\circ$; $AC$ chung; $AB = AD = %s\\text{ cm}$ & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta ABM$ và $\\Delta ADN$ & $\\widehat{ABM} = \\widehat{ADN} = 90^\\circ$; $AB = AD = %s\\text{ cm}$; $BM = DN = %s\\text{ cm}$ & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ABC$ (vuông tại $B$) và $\\Delta ADC$ (vuông tại $D$), ta có:\\* '
            '$AC$ là cạnh huyền chung;\\* '
            '$AB = AD = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta ABC = \\Delta ADC$ (cạnh huyền -- cạnh góc vuông).\\* '
            'Suy ra $\\widehat{ACB} = \\widehat{ACD}$ (hai góc tương ứng), do đó $AC$ là tia phân giác của $\\widehat{BCD}$.\n'
            '\\item Vì $\\widehat{ABC} = 90^\\circ$ nên góc kề bù $\\widehat{ABM} = 90^\\circ$. Tương tự $\\widehat{ADN} = 90^\\circ$.\\* '
            'Xét hai tam giác vuông $\\Delta ABM$ (vuông tại $B$) và $\\Delta ADN$ (vuông tại $D$), ta có:\\* '
            '$AB = AD = %s\\text{ cm}$; $BM = DN = %s\\text{ cm}$.\\* '
            'Vậy $\\Delta ABM = \\Delta ADN$ (hai cạnh góc vuông), suy ra $AM = AN$.\\* '
            'Lại có $CM = CB + BM$ và $CN = CD + DN$. Vì $CB = CD$ (do $\\Delta ABC = \\Delta ADC$) và $BM = DN$ nên $CM = CN$.\\* '
            'Gọi $K$ là giao điểm của $AC$ và $MN$. Xét $\\Delta CMK$ và $\\Delta CNK$ có $CM = CN$, $\\widehat{MCK} = \\widehat{NCK}$, $CK$ chung nên $\\Delta CMK = \\Delta CNK$ (c.g.c).\\* '
            'Suy ra $KM = KN$ và $\\widehat{CKM} = \\widehat{CKN} = 90^\\circ$, tức $AC$ là đường trung trực của đoạn thẳng $MN$.\n'
            '\\end{enumEX}'
            % (ab, ab, bm, ab, ab, bm)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
