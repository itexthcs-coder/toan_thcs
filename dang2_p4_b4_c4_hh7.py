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

def bt_dang2_p4_b4_c4_hh7(self):
    # Dạng 2: Chứng minh thẳng hàng dựa vào tính chất tia phân giác và tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        h_cao = random.randint(4, 9)
        bc_len = random.randint(8, 14)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (2.5,4.2);\n'
            '\\coordinate (D) at (3.94,1.79);\n'
            '\\coordinate (E) at (1.06,1.79);\n'
            '\\coordinate (H) at (2.5,1.12);\n'
            '\\coordinate (M) at (2.5,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (B)--(D) (C)--(E);\n'
            '\\draw[line width=1pt, dashed] (A)--(M);\n'
            '\\draw[line width=1pt] (3.76,1.68)--(3.65,1.86)--(3.83,1.97);\n'
            '\\draw[line width=1pt] (1.24,1.68)--(1.35,1.86)--(1.17,1.97);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[above left] {$E$};\n'
            '\\fill (H) circle (1pt) node[below left] {$H$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác nhọn $ABC$ có cạnh $BC = %s\\text{ cm}$. Kẻ hai đường cao $BD \\perp AC$ tại $D$ và $CE \\perp AB$ tại $E$. '
            'Biết rằng hai đường cao này có độ dài bằng nhau và cùng bằng $%s\\text{ cm}$. Gọi $H$ là giao điểm của $BD$ và $CE$.\\* '
            'a) Chứng minh $\\Delta BCD = \\Delta CBE$, từ đó suy ra $\\Delta HBE = \\Delta HCD$.\\* '
            'b) Gọi $M$ là trung điểm của cạnh $BC$. Chứng minh ba điểm $A, H, M$ thẳng hàng.'
            '%s'
            % (bc_len, h_cao, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Điều kiện bằng nhau} & \\textbf{Trường hợp áp dụng} \\\\ \n'
            '\\hline\n'
            '$\\Delta BCD$ và $\\Delta CBE$ & $\\widehat{BDC} = \\widehat{CEB} = 90^\\circ$; $BC$ chung; $BD = CE = %s\\text{ cm}$ & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta HBE$ và $\\Delta HCD$ & $\\widehat{HEB} = \\widehat{HDC} = 90^\\circ$; $BE = CD$; $\\widehat{EHB} = \\widehat{DHC}$ & Cạnh góc vuông -- góc nhọn kề \\\\ \n'
            '\\hline\n'
            '$\\Delta AEH$ và $\\Delta ADH$ & $\\widehat{AEH} = \\widehat{ADH} = 90^\\circ$; $AH$ chung; $HE = HD$ & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta BCD$ (vuông tại $D$) và $\\Delta CBE$ (vuông tại $E$), ta có:\\* '
            '$BC$ là cạnh huyền chung;\\* '
            '$BD = CE = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta BCD = \\Delta CBE$ (cạnh huyền -- cạnh góc vuông).\\* '
            'Suy ra $CD = BE$ (hai cạnh tương ứng).\\* '
            'Xét hai tam giác vuông $\\Delta HBE$ (vuông tại $E$) và $\\Delta HCD$ (vuông tại $D$), ta có:\\* '
            '$BE = CD$ (chứng minh trên);\\* '
            '$\\widehat{EHB} = \\widehat{DHC}$ (hai góc đối đỉnh), suy ra $\\widehat{EBH} = \\widehat{DCH}$ (cùng phụ với hai góc bằng nhau).\\* '
            'Vậy $\\Delta HBE = \\Delta HCD$ (cạnh góc vuông -- góc nhọn kề).\n'
            '\\item Từ $\\Delta HBE = \\Delta HCD$, ta suy ra $HB = HC$ và $HE = HD$.\\* '
            'Xét hai tam giác vuông $\\Delta AEH$ (vuông tại $E$) và $\\Delta ADH$ (vuông tại $D$), ta có: $AH$ là cạnh huyền chung và $HE = HD$.\\* '
            'Vậy $\\Delta AEH = \\Delta ADH$ (cạnh huyền -- cạnh góc vuông), suy ra $AE = AD$.\\* '
            'Mặt khác, $AB = AE + EB$ và $AC = AD + DC$, mà $AE = AD$ và $EB = DC$ nên $AB = AC$.\\* '
            'Xét $\\Delta ABM$ và $\\Delta ACM$ có $AB = AC$, $MB = MC$ ($M$ là trung điểm $BC$), $AM$ chung nên $\\Delta ABM = \\Delta ACM$ (c.c.c), suy ra $\\widehat{BAM} = \\widehat{CAM}$.\\* '
            'Tương tự, $\\Delta HBM = \\Delta HCM$ (c.c.c) nên $\\widehat{BHM} = \\widehat{CHM}$.\\* '
            'Vì $\\Delta ABH = \\Delta ACH$ (c.c.c) nên $\\widehat{BAH} = \\widehat{CAH}$, tức tia $AH$ và tia $AM$ đều là tia phân giác của $\\widehat{BAC}$.\\* '
            'Do đó tia $AH$ trùng với tia $AM$, hay ba điểm $A, H, M$ thẳng hàng.\n'
            '\\end{enumEX}'
            % (h_cao, h_cao)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
