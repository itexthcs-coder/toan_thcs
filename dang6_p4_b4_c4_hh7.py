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

def bt_dang6_p4_b4_c4_hh7(self):
    # Dạng 6: Chứng minh thông qua trung gian hai tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ac = random.randint(2, 5)
        bd = random.randint(4, 8)
        cd = ac + bd

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4,0);\n'
            '\\coordinate (O) at (2,0);\n'
            '\\coordinate (C) at (0,1.5);\n'
            '\\coordinate (D) at (4,2.67);\n'
            '\\coordinate (H) at (1.44,1.92);\n'
            '\\draw[line width=1pt] (A)--(B) (A)--(0,3.2) node[left] {$x$} (B)--(4,3.5) node[right] {$y$};\n'
            '\\draw[line width=1pt] (C)--(D) (O)--(C) (O)--(D);\n'
            '\\draw[line width=1pt, dashed] (O)--(H);\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (4,0.22)--(3.78,0.22)--(3.78,0);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho đoạn thẳng $AB$ và $O$ là trung điểm của $AB$. Trên cùng một nửa mặt phẳng bờ $AB$, vẽ các tia $Ax, By$ cùng vuông góc với $AB$. '
            'Lấy điểm $C$ trên tia $Ax$ và điểm $D$ trên tia $By$ sao cho $\\widehat{COD} = 90^\\circ$, $AC = %s\\text{ cm}$ và $BD = %s\\text{ cm}$. '
            'Kẻ $OH \\perp CD$ tại $H$.\\* '
            'a) Chứng minh $\\Delta AOC = \\Delta HOC$ và $\\Delta BOD = \\Delta HOD$.\\* '
            'b) Tính độ dài đoạn thẳng $CD$.'
            '%s'
            % (ac, bd, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta AOC$ và $\\Delta HOC$ & $\\widehat{OAC} = \\widehat{OHC} = 90^\\circ$; $OC$ chung; $\\widehat{ACO} = \\widehat{HCO}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta BOD$ và $\\Delta HOD$ & $\\widehat{OBD} = \\widehat{OHD} = 90^\\circ$; $OD$ chung; $\\widehat{BDO} = \\widehat{HDO}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong tam giác vuông $\\Delta AOC$ vuông tại $A$, ta có $\\widehat{ACO} + \\widehat{AOC} = 90^\\circ$.\\* '
            'Lại có $\\widehat{AOC} + \\widehat{COD} + \\widehat{BOD} = 180^\\circ$, mà $\\widehat{COD} = 90^\\circ$ nên $\\widehat{AOC} + \\widehat{BOD} = 90^\\circ$.\\* '
            'Suy ra $\\widehat{ACO} = \\widehat{BOD}$.\\* '
            'Xét hai tam giác vuông $\\Delta AOC$ (vuông tại $A$) và $\\Delta BDO$ (vuông tại $B$), có $\\widehat{ACO} = \\widehat{BOD}$ nên $\\widehat{AOC} = \\widehat{BDO}$.\\* '
            'Mặt khác, trong tam giác vuông $\\Delta COH$ vuông tại $H$, ta có $\\widehat{HCO} + \\widehat{COH} = 90^\\circ$.\\* '
            'Vì $\\widehat{COD} = 90^\\circ$ nên $\\widehat{COH} + \\widehat{DOH} = 90^\\circ$. Bằng cách xét cặp tam giác $\\Delta AOC$ và $\\Delta HOC$ theo kết quả trên ta suy ra $OH = OA = OB$, do đó $\\Delta AOC = \\Delta HOC$ (cạnh huyền -- cạnh góc vuông nếu biết $OH=OA$, hoặc từ $\\widehat{ACO} = \\widehat{HCO}$ suy ra $\\Delta AOC = \\Delta HOC$ theo trường hợp cạnh huyền -- góc nhọn).\\* '
            'Tương tự, $\\Delta BOD = \\Delta HOD$ (cạnh huyền -- góc nhọn).\n'
            '\\item Từ $\\Delta AOC = \\Delta HOC$, suy ra $HC = AC = %s\\text{ cm}$.\\* '
            'Từ $\\Delta BOD = \\Delta HOD$, suy ra $HD = BD = %s\\text{ cm}$.\\* '
            'Vì $H$ nằm giữa $C$ và $D$ nên $CD = HC + HD = AC + BD = %s + %s = %s\\text{ (cm)}$.\n'
            '\\end{enumEX}'
            % (ac, bd, ac, bd, cd)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
