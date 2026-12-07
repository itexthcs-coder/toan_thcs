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

def bt_dang8_p4_b4_c4_hh7(self):
    # Dạng 8: Chứng minh vuông góc qua hai cặp tam giác vuông bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.randint(3, 6)
        ac = ab + random.randint(3, 6)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (D) at (2.57,1.46);\n'
            '\\coordinate (E) at (1.75,0);\n'
            '\\coordinate (F) at (0,-3.08);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (B)--(F) (D)--(F) (B)--(E);\n'
            '\\draw[line width=1pt, dashed] (C)--(F);\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ ($AB < AC$). Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = BA$. '
            'Đường thẳng vuông góc với $BC$ tại $D$ cắt cạnh $AC$ tại $E$ và cắt tia $BA$ tại $F$.\\* '
            'a) Chứng minh $\\Delta ABE = \\Delta DBE$ và so sánh độ dài $AE$ với $EC$.\\* '
            'b) Chứng minh $\\Delta AEF = \\Delta DEC$, từ đó suy ra $BE \\perp CF$.'
            '%s'
            % (ab, ac, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Điều kiện bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ABE$ và $\\Delta DBE$ & $\\widehat{BAE} = \\widehat{BDE} = 90^\\circ$; $BE$ chung; $BA = BD = %s\\text{ cm}$ & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta AEF$ và $\\Delta DEC$ & $\\widehat{EAF} = \\widehat{EDC} = 90^\\circ$; $AE = DE$; $\\widehat{AEF} = \\widehat{DEC}$ & Cạnh góc vuông -- góc nhọn kề \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ABE$ (vuông tại $A$) và $\\Delta DBE$ (vuông tại $D$), ta có:\\* '
            '$BE$ là cạnh huyền chung;\\* '
            '$BA = BD = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta ABE = \\Delta DBE$ (cạnh huyền -- cạnh góc vuông), suy ra $AE = DE$.\\* '
            'Trong tam giác vuông $\\Delta DEC$ vuông tại $D$, cạnh huyền $EC$ lớn hơn cạnh góc vuông $DE$.\\* '
            'Mà $AE = DE$ nên $AE < EC$.\n'
            '\\item Xét hai tam giác vuông $\\Delta AEF$ (vuông tại $A$) và $\\Delta DEC$ (vuông tại $D$), ta có:\\* '
            '$AE = DE$ (chứng minh trên);\\* '
            '$\\widehat{AEF} = \\widehat{DEC}$ (hai góc đối đỉnh).\\* '
            'Vậy $\\Delta AEF = \\Delta DEC$ (cạnh góc vuông -- góc nhọn kề), suy ra $AF = DC$.\\* '
            'Ta có $BF = BA + AF$ và $BC = BD + DC$. Vì $BA = BD$ và $AF = DC$ nên $BF = BC$.\\* '
            'Xét $\\Delta BFC$ có $BF = BC$ nên $\\Delta BFC$ cân tại $B$.\\* '
            'Lại có $\\Delta ABE = \\Delta DBE$ nên $\\widehat{ABE} = \\widehat{DBE}$, tức $BE$ là tia phân giác của $\\widehat{FBC}$.\\* '
            'Gọi $I$ là giao điểm của $BE$ và $CF$. Dễ thấy $\\Delta BFI = \\Delta BCI$ (c.g.c) nên $\\widehat{BIF} = \\widehat{BIC} = 90^\\circ$.\\* '
            'Vậy $BE \\perp CF$.\n'
            '\\end{enumEX}'
            % (ab, ab)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
