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

def bt_dang1_p4_b4_c4_hh7(self):
    # Dạng 1: Chứng minh đường trung trực thông qua hai cặp tam giác vuông bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.randint(3, 6)
        oc = oa + random.randint(2, 5)
        goc = random.choice([40, 50, 60])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (3,0);\n'
            '\\coordinate (D) at (3.2,3.8);\n'
            '\\coordinate (B) at (1.92,2.28);\n'
            '\\coordinate (H) at (1.1,1.31);\n'
            '\\coordinate (K) at (1.82,0);\n'
            '\\coordinate (I) at (1.51,0.89);\n'
            '\\draw[line width=1pt] (O)--(5.6,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (O)--(3.6,4.28) node[above left] {$y$};\n'
            '\\draw[line width=1pt] (A)--(H) (B)--(K) (C)--(D) (O)--(3.3,1.95);\n'
            '\\draw[line width=1pt] (1.26,1.18)--(1.39,1.34)--(1.23,1.47);\n'
            '\\draw[line width=1pt] (1.82,0.2)--(2.02,0.2)--(2.02,0);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho góc nhọn $xOy$ có số đo bằng $%s^\\circ$. Trên tia $Ox$ lấy hai điểm $A, C$ sao cho $OA = %s\\text{ cm}$, $OC = %s\\text{ cm}$. '
            'Trên tia $Oy$ lấy hai điểm $B, D$ sao cho $OB = %s\\text{ cm}$, $OD = %s\\text{ cm}$. '
            'Kẻ $AH \\perp Oy$ ($H \\in Oy$) và $BK \\perp Ox$ ($K \\in Ox$). Gọi $I$ là giao điểm của $AH$ và $BK$.\\* '
            'a) Chứng minh $\\Delta OAH = \\Delta OBK$ và $IA = IB$.\\* '
            'b) Chứng minh $OI$ là đường trung trực của đoạn thẳng $CD$.'
            '%s'
            % (goc, oa, oc, oa, oc, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác xét} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp bằng nhau} \\\\ \n'
            '\\hline\n'
            '$\\Delta OAH$ và $\\Delta OBK$ & $\\widehat{OHA} = \\widehat{OKB} = 90^\\circ$; $OA = OB = %s\\text{ cm}$; $\\widehat{O}$ chung & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta IAK$ và $\\Delta IBH$ & $\\widehat{IKA} = \\widehat{IHB} = 90^\\circ$; $AK = BH$; $\\widehat{KAI} = \\widehat{HBI}$ & Cạnh góc vuông -- góc nhọn kề \\\\ \n'
            '\\hline\n'
            '$\\Delta OIC$ và $\\Delta OID$ & $OC = OD = %s\\text{ cm}$; $\\widehat{COI} = \\widehat{DOI}$; $OI$ chung & Cạnh -- góc -- cạnh \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta OAH$ (vuông tại $H$) và $\\Delta OBK$ (vuông tại $K$), ta có:\\* '
            '$OA = OB = %s\\text{ cm}$ (theo giả thiết);\\* '
            '$\\widehat{AOH} = \\widehat{BOK} = %s^\\circ$ (góc chung).\\* '
            'Vậy $\\Delta OAH = \\Delta OBK$ (cạnh huyền -- góc nhọn).\\* '
            'Suy ra $OH = OK$ và $\\widehat{OAH} = \\widehat{OBK}$ (các cạnh và các góc tương ứng).\\* '
            'Ta có $AK = OA - OK$ và $BH = OB - OH$. Vì $OA = OB$ và $OK = OH$ nên $AK = BH$.\\* '
            'Xét hai tam giác vuông $\\Delta IAK$ (vuông tại $K$) và $\\Delta IBH$ (vuông tại $H$), ta có:\\* '
            '$AK = BH$ (chứng minh trên);\\* '
            '$\\widehat{KAI} = \\widehat{HBI}$ (vì $\\widehat{OAH} = \\widehat{OBK}$).\\* '
            'Vậy $\\Delta IAK = \\Delta IBH$ (cạnh góc vuông -- góc nhọn kề), suy ra $IA = IB$ (hai cạnh tương ứng).\n'
            '\\item Xét hai tam giác vuông $\\Delta OAI$ và $\\Delta OBI$ không vuông nhưng có:\\* '
            '$OA = OB$, $IA = IB$, $OI$ là cạnh chung nên $\\Delta OAI = \\Delta OBI$ (c.c.c).\\* '
            'Suy ra $\\widehat{AOI} = \\widehat{BOI}$, tức là $OI$ là tia phân giác của $\\widehat{xOy}$.\\* '
            'Xét $\\Delta OIC$ và $\\Delta OID$, ta có: $OC = OD = %s\\text{ cm}$, $\\widehat{COI} = \\widehat{DOI}$, $OI$ là cạnh chung.\\* '
            'Vậy $\\Delta OIC = \\Delta OID$ (c.g.c), suy ra $IC = ID$ và $\\widehat{OIC} = \\widehat{OID}$.\\* '
            'Gọi $M$ là giao điểm của $OI$ và $CD$. Tương tự ta có $\\Delta OMC = \\Delta OMD$ (c.g.c) nên $MC = MD$ và $\\widehat{OMC} = \\widehat{OMD} = 90^\\circ$.\\* '
            'Do đó $OI$ vuông góc với $CD$ tại trung điểm $M$ của $CD$, hay $OI$ là đường trung trực của đoạn thẳng $CD$.\n'
            '\\end{enumEX}'
            % (oa, oc, oa, goc, oc)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
