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

def bt_dang11_p4_b4_c4_hh7(self):
    # Dạng 11: Cặp tam giác vuông bằng nhau trong cấu hình hình chữ nhật
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ad = random.randint(4, 7)
        ab = 2 * random.randint(3, 6)
        mb = ab // 2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (6,3);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (M) at (3,3);\n'
            '\\coordinate (N) at (3,0);\n'
            '\\coordinate (H) at (1.5,1.5);\n'
            '\\coordinate (I) at (4.5,1.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (A)--(N) (M)--(C);\n'
            '\\draw[line width=1pt, dashed] (M)--(H) (B)--(I);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $AD = %s\\text{ cm}$. Gọi $M$ là trung điểm của $AB$. '
            'Trên cạnh $CD$ lấy điểm $N$ sao cho $CN = BM$. Kẻ $MH \\perp AN$ tại $H$ và $BI \\perp MC$ tại $I$.\\* '
            'a) Chứng minh $\\Delta ADN = \\Delta BCM$.\\* '
            'b) Chứng minh $\\Delta AHM = \\Delta BIM$, từ đó suy ra $MH = BI$.'
            '%s'
            % (ab, ad, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ADN$ và $\\Delta BCM$ & $\\widehat{ADN} = \\widehat{BCM} = 90^\\circ$; $AD = BC = %s\\text{ cm}$; $DN = CM = %s\\text{ cm}$ & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta AHM$ và $\\Delta BIM$ & $\\widehat{AHM} = \\widehat{BIM} = 90^\\circ$; $AM = BM = %s\\text{ cm}$; $\\widehat{HAM} = \\widehat{IBM}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $ABCD$ là hình chữ nhật nên $AB = CD = %s\\text{ cm}$, $AD = BC = %s\\text{ cm}$ và $\\widehat{D} = \\widehat{C} = 90^\\circ$.\\* '
            'Vì $M$ là trung điểm của $AB$ nên $AM = BM = \\dfrac{%s}{2} = %s\\text{ cm}$.\\* '
            'Suy ra $CN = BM = %s\\text{ cm}$ và $DN = CD - CN = %s - %s = %s\\text{ cm}$.\\* '
            'Xét hai tam giác vuông $\\Delta ADN$ (vuông tại $D$) và $\\Delta BCM$ (vuông tại $C$), ta có: $AD = BC = %s\\text{ cm}$ và $DN = CM = %s\\text{ cm}$.\\* '
            'Vậy $\\Delta ADN = \\Delta BCM$ (hai cạnh góc vuông).\n'
            '\\item Từ $\\Delta ADN = \\Delta BCM$, ta suy ra $\\widehat{DAN} = \\widehat{CBM}$.\\* '
            'Mặt khác $\\widehat{HAM} = 90^\\circ - \\widehat{DAN}$ và $\\widehat{IBM} = 90^\\circ - \\widehat{CBM}$ nên $\\widehat{HAM} = \\widehat{IBM}$.\\* '
            'Xét hai tam giác vuông $\\Delta AHM$ (vuông tại $H$) và $\\Delta BIM$ (vuông tại $I$), ta có: $AM = BM = %s\\text{ cm}$ và $\\widehat{HAM} = \\widehat{IBM}$.\\* '
            'Vậy $\\Delta AHM = \\Delta BIM$ (cạnh huyền -- góc nhọn), suy ra $MH = BI$ (hai cạnh tương ứng).\n'
            '\\end{enumEX}'
            % (ad, mb, mb, ab, ad, ab, mb, mb, ab, mb, mb, ad, mb, mb)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
