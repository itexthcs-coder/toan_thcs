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

def bt_dang5_p4_b4_c4_hh7(self):
    # Dạng 5: Khai thác góc 45 độ và hình vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        canh = random.randint(6, 12)
        be = random.randint(2, canh - 3)
        df = random.randint(1, canh - 2)
        ef = be + df

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,4);\n'
            '\\coordinate (B) at (4,4);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (E) at (4,2.6);\n'
            '\\coordinate (F) at (1.5,0);\n'
            '\\coordinate (K) at (4,5.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (A)--(E) (A)--(F) (E)--(F);\n'
            '\\draw[line width=1pt, dashed] (B)--(K)--(A);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$. Lấy điểm $E$ trên cạnh $BC$ và điểm $F$ trên cạnh $CD$ sao cho $\\widehat{EAF} = 45^\\circ$, '
            '$BE = %s\\text{ cm}$ và $DF = %s\\text{ cm}$. Trên tia đối của tia $BC$ lấy điểm $K$ sao cho $BK = DF$.\\* '
            'a) Chứng minh $\\Delta ADF = \\Delta ABK$.\\* '
            'b) Chứng minh $\\Delta AEF = \\Delta AEK$, từ đó tính độ dài đoạn thẳng $EF$.'
            '%s'
            % (canh, be, df, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ADF$ và $\\Delta ABK$ & $\\widehat{ADF} = \\widehat{ABK} = 90^\\circ$; $AD = AB = %s\\text{ cm}$; $DF = BK = %s\\text{ cm}$ & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta AEF$ và $\\Delta AEK$ & $AF = AK$; $\\widehat{EAF} = \\widehat{EAK} = 45^\\circ$; $AE$ chung & Cạnh -- góc -- cạnh \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ADF$ (vuông tại $D$) và $\\Delta ABK$ (vuông tại $B$), ta có:\\* '
            '$AD = AB = %s\\text{ cm}$ (cạnh hình vuông $ABCD$);\\* '
            '$DF = BK = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta ADF = \\Delta ABK$ (hai cạnh góc vuông).\n'
            '\\item Từ $\\Delta ADF = \\Delta ABK$, ta suy ra $AF = AK$ và $\\widehat{DAF} = \\widehat{BAK}$.\\* '
            'Vì $ABCD$ là hình vuông nên $\\widehat{BAD} = 90^\\circ$, suy ra $\\widehat{DAF} + \\widehat{BAE} = 90^\\circ - \\widehat{EAF} = 90^\\circ - 45^\\circ = 45^\\circ$.\\* '
            'Do đó $\\widehat{EAK} = \\widehat{BAK} + \\widehat{BAE} = \\widehat{DAF} + \\widehat{BAE} = 45^\\circ = \\widehat{EAF}$.\\* '
            'Xét $\\Delta AEF$ và $\\Delta AEK$ có: $AF = AK$, $\\widehat{EAF} = \\widehat{EAK} = 45^\\circ$, $AE$ là cạnh chung.\\* '
            'Vậy $\\Delta AEF = \\Delta AEK$ (c.g.c), suy ra $EF = EK$.\\* '
            'Vì $B$ nằm giữa $K$ và $E$ nên $EK = EB + BK = BE + DF = %s + %s = %s\\text{ (cm)}$.\\* '
            'Vậy $EF = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (canh, df, canh, df, be, df, ef, ef)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
