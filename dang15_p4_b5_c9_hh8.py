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


def bt_dang15_p4_b5_c9_hh8(self):
    # Dạng 15: Tam giác đồng dạng kết hợp đường trung bình và trực tâm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_val = random.choice([1, 2])
        bh = 9 * k_val
        hc = 16 * k_val
        ah = 12 * k_val
        bc = bh + hc
        ab = 15 * k_val
        ac = 20 * k_val
        hn = hc // 2
        an = 10 * k_val
        s_ahn = (ah * hn) // 2

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.8,2.4);\n'
            '\\coordinate (H) at (1.8,0);\n'
            '\\coordinate (M) at ($(A)!0.5!(C)$);\n'
            '\\coordinate (N) at ($(H)!0.5!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(H) (M)--(N) (A)--(N);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có đường cao $AH$. Biết $BH = %s\\text{ cm}$, $HC = %s\\text{ cm}$, $AH = %s\\text{ cm}$. '
            'Gọi $M$ là trung điểm của $AC$, kẻ $MN \\perp BC$ tại $N$.\\\n'
            'a) Chứng minh $\\Delta ABC$ vuông tại $A$ và tính độ dài đoạn thẳng $AN$.\\\n'
            'b) Chứng minh $\\Delta MNC \\backsim \\Delta AHC$ và tính diện tích tam giác $AHN$.\n%s'
            % (bh, hc, ah, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Áp dụng định lí Pythagore cho hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$:\\\n'
            '$AB = \\sqrt{AH^2 + BH^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$; \\; '
            '$AC = \\sqrt{AH^2 + HC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\\n'
            'Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s = (%s + %s)^2 = BC^2$, nên $\\Delta ABC$ vuông tại $A$ (định lí Pythagore đảo).\\\n'
            'Vì $MN \\perp BC$ và $AH \\perp BC$ nên $MN // AH$. Trong $\\Delta AHC$, $M$ là trung điểm của $AC$ và $MN // AH$ nên $N$ là trung điểm của $HC$.\\\n'
            'Suy ra $HN = \\frac{HC}{2} = \\frac{%s}{2} = %s\\text{ cm}$.\\\n'
            'Áp dụng định lí Pythagore cho $\\Delta AHN$ vuông tại $H$: $AN = \\sqrt{AH^2 + HN^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\n'
            '\\item Xét hai tam giác vuông $\\Delta MNC$ (vuông tại $N$) và $\\Delta AHC$ (vuông tại $H$) có góc nhọn $\\widehat{C}$ chung nên $\\Delta MNC \\backsim \\Delta AHC$.\\\n'
            'Diện tích tam giác vuông $AHN$ là:\\\n'
            '$S_{AHN} = \\frac{1}{2} \\cdot AH \\cdot HN = \\frac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.\n'
            '\\end{enumEX}'
            % (
                ah, bh, ab, ah, hc, ac,
                ab, ac, bc*bc, bh, hc,
                hc, hn, ah, hn, an,
                ah, hn, s_ahn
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
