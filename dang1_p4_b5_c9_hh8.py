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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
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


def bt_dang1_p4_b5_c9_hh8(self):
    # Dạng 1: Hình đồng dạng phối cảnh trong hệ trục tọa độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_den = random.choice([2, 3])
        xA = k_den * random.choice([-2, -1, 1, 2])
        yA = k_den * random.choice([1, 2])
        xB = k_den * random.choice([-2, -1])
        yB = k_den * random.choice([-2, -1])
        xC = k_den * random.choice([1, 2])
        yC = k_den * random.choice([-2, -1])

        xA1, yA1 = xA // k_den, yA // k_den
        xB1, yB1 = xB // k_den, yB // k_den
        xC1, yC1 = xC // k_den, yC // k_den
        k_sq = k_den * k_den

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.6, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (-4.5,0)--(4.5,0) node[below] {$x$};\n'
            '\\draw[->, line width=1pt] (0,-4.5)--(0,4.5) node[left] {$y$};\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (-2,4);\n'
            '\\coordinate (B) at (-4,-2);\n'
            '\\coordinate (C) at (4,-2);\n'
            '\\coordinate (A1) at (-1,2);\n'
            '\\coordinate (B1) at (-2,-1);\n'
            '\\coordinate (C1) at (2,-1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle;\n'
            '\\draw[line width=1pt, dashed] (O)--(A) (O)--(B) (O)--(C);\n'
            '\\fill (O) circle (1pt) node[below right] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (A1) circle (1pt) node[above right] {$A\\prime$};\n'
            '\\fill (B1) circle (1pt) node[above left] {$B\\prime$};\n'
            '\\fill (C1) circle (1pt) node[above right] {$C\\prime$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Trong mặt phẳng tọa độ $Oxy$, cho tam giác $ABC$ có tọa độ các đỉnh là $A(%s; %s)$, $B(%s; %s)$, $C(%s; %s)$. '
            'Gọi $\\Delta A\\prime B\\prime C\\prime$ là hình đồng dạng phối cảnh của $\\Delta ABC$ với tâm phối cảnh là gốc tọa độ $O(0; 0)$ '
            'và tỉ số đồng dạng $k = \\frac{1}{%s}$ (các điểm $A\\prime, B\\prime, C\\prime$ lần lượt nằm trên các tia $OA, OB, OC$).\\\n'
            'a) Tìm tọa độ các đỉnh $A\\prime, B\\prime, C\\prime$.\\\n'
            'b) Tính tỉ số diện tích của $\\Delta A\\prime B\\prime C\\prime$ và $\\Delta ABC$.\n%s'
            % (xA, yA, xB, yB, xC, yC, k_den, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\Delta A\\prime B\\prime C\\prime$ là hình đồng dạng phối cảnh của $\\Delta ABC$ tâm $O(0; 0)$ với tỉ số đồng dạng $k = \\frac{1}{%s}$ '
            'và các điểm $A\\prime, B\\prime, C\\prime$ nằm trên các tia $OA, OB, OC$ nên ta có: $OA\\prime = \\frac{1}{%s}OA$, $OB\\prime = \\frac{1}{%s}OB$, $OC\\prime = \\frac{1}{%s}OC$.\\\n'
            'Do đó, tọa độ các điểm $A\\prime, B\\prime, C\\prime$ bằng $\\frac{1}{%s}$ tọa độ tương ứng của các điểm $A, B, C$. Ta lập bảng tọa độ sau:\\\n'
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Đỉnh $\\Delta ABC$ & Công thức tính & Tọa độ đỉnh $\\Delta A\\prime B\\prime C\\prime$ \\\\\n'
            '\\hline\n'
            '$A(%s; %s)$ & $x_{A\\prime} = \\frac{%s}{%s} = %s; \\; y_{A\\prime} = \\frac{%s}{%s} = %s$ & $A\\prime(%s; %s)$ \\\\\n'
            '\\hline\n'
            '$B(%s; %s)$ & $x_{B\\prime} = \\frac{%s}{%s} = %s; \\; y_{B\\prime} = \\frac{%s}{%s} = %s$ & $B\\prime(%s; %s)$ \\\\\n'
            '\\hline\n'
            '$C(%s; %s)$ & $x_{C\\prime} = \\frac{%s}{%s} = %s; \\; y_{C\\prime} = \\frac{%s}{%s} = %s$ & $C\\prime(%s; %s)$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\n'
            'Vậy $A\\prime(%s; %s)$, $B\\prime(%s; %s)$, $C\\prime(%s; %s)$.\n'
            '\\item Vì $\\Delta A\\prime B\\prime C\\prime \\backsim \\Delta ABC$ theo tỉ số đồng dạng $k = \\frac{1}{%s}$ nên tỉ số diện tích của hai tam giác bằng bình phương tỉ số đồng dạng:\\\n'
            '$\\frac{S_{A\\prime B\\prime C\\prime}}{S_{ABC}} = k^2 = \\left(\\frac{1}{%s}\\right)^2 = \\frac{1}{%s}$.\n'
            '\\end{enumEX}'
            % (
                k_den, k_den, k_den, k_den, k_den,
                xA, yA, xA, k_den, xA1, yA, k_den, yA1, xA1, yA1,
                xB, yB, xB, k_den, xB1, yB, k_den, yB1, xB1, yB1,
                xC, yC, xC, k_den, xC1, yC, k_den, yC1, xC1, yC1,
                xA1, yA1, xB1, yB1, xC1, yC1,
                k_den, k_den, k_sq
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
