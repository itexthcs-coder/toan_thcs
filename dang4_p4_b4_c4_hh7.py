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

def bt_dang4_p4_b4_c4_hh7(self):
    # Dạng 4: Trường hợp đường thẳng d cắt cạnh của tam giác vuông cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        be = random.randint(2, 5)
        cf = be + random.randint(3, 6)
        ef = cf - be

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (E) at (1.5,0);\n'
            '\\coordinate (F) at (3.5,0);\n'
            '\\coordinate (B) at (1.5,1.5);\n'
            '\\coordinate (C) at (3.5,-3.5);\n'
            '\\draw[line width=1pt] (-0.8,0)--(4.5,0) node[below] {$d$};\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (B)--(E) (C)--(F);\n'
            '\\draw[line width=1pt] (1.5,0.22)--(1.28,0.22)--(1.28,0);\n'
            '\\draw[line width=1pt] (3.5,-0.22)--(3.28,-0.22)--(3.28,0);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (E) circle (1pt) node[below left] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông cân tại $A$. Đường thẳng $d$ đi qua $A$ và cắt đoạn thẳng $BC$ tại điểm $M$ ($MB < MC$). '
            'Kẻ $BE \\perp d$ tại $E$ và $CF \\perp d$ tại $F$. Biết $BE = %s\\text{ cm}$ và $CF = %s\\text{ cm}$.\\* '
            'a) Chứng minh $\\Delta ABE = \\Delta CAF$.\\* '
            'b) Tính độ dài đoạn thẳng $EF$ và chứng minh hệ thức $EF = CF - BE$.'
            '%s'
            % (be, cf, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Yếu tố} & \\textbf{Giá trị} & \\textbf{Giải thích} \\\\ \n'
            '\\hline\n'
            '$BE$ & $%s\\text{ cm}$ & Giả thiết \\\\ \n'
            '\\hline\n'
            '$CF$ & $%s\\text{ cm}$ & Giả thiết \\\\ \n'
            '\\hline\n'
            '$AE$ & $%s\\text{ cm}$ & $AE = CF$ (hai cạnh tương ứng) \\\\ \n'
            '\\hline\n'
            '$AF$ & $%s\\text{ cm}$ & $AF = BE$ (hai cạnh tương ứng) \\\\ \n'
            '\\hline\n'
            '$EF$ & $%s\\text{ cm}$ & $EF = AE - AF = CF - BE$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\Delta ABC$ vuông cân tại $A$ nên $AB = AC$ và $\\widehat{BAC} = 90^\\circ$.\\* '
            'Do tia $AM$ nằm giữa hai tia $AB$ và $AC$ nên $\\widehat{BAE} + \\widehat{CAF} = \\widehat{BAC} = 90^\\circ$.\\* '
            'Trong tam giác vuông $\\Delta CAF$ vuông tại $F$, ta có $\\widehat{ACF} + \\widehat{CAF} = 90^\\circ$.\\* '
            'Suy ra $\\widehat{BAE} = \\widehat{ACF}$ (cùng phụ với $\\widehat{CAF}$).\\* '
            'Xét hai tam giác vuông $\\Delta ABE$ (vuông tại $E$) và $\\Delta CAF$ (vuông tại $F$), ta có:\\* '
            '$AB = AC$ (chứng minh trên);\\* '
            '$\\widehat{BAE} = \\widehat{ACF}$ (chứng minh trên).\\* '
            'Vậy $\\Delta ABE = \\Delta CAF$ (cạnh huyền -- góc nhọn).\n'
            '\\item Từ $\\Delta ABE = \\Delta CAF$, ta có $AE = CF = %s\\text{ cm}$ và $AF = BE = %s\\text{ cm}$.\\* '
            'Vì $MB < MC$ nên điểm $F$ nằm giữa hai điểm $A$ và $E$ (hoặc $AF < AE$).\\* '
            'Do đó: $EF = AE - AF = CF - BE = %s - %s = %s\\text{ (cm)}$.\n'
            '\\end{enumEX}'
            % (be, cf, cf, be, ef, cf, be, cf, be, ef)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
