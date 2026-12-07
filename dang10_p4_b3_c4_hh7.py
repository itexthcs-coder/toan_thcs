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
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang10_p4_b3_c4_hh7(self):
    # Dạng 10: Vận dụng g.c.g kết hợp tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_B = random.choice([50, 60, 70, 80])
        half_B = ang_B // 2
        ang_A = 180 - 2 * ang_B
        len_AB = random.randint(6, 12)
        len_AM = random.randint(3, len_AB - 2)
        len_CM = len_AB - len_AM

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.8);\n"
            "\\coordinate (B) at (-1.8,0);\n"
            "\\coordinate (C) at (1.8,0);\n"
            "\\coordinate (M) at ($(A)!0.55!(C)$);\n"
            "\\coordinate (N) at ($(A)!0.55!(B)$);\n"
            "\\coordinate (I) at (intersection of B--M and C--N);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M) (C)--(N);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (M) circle (1pt) node[right] {$M$};\n"
            "\\fill (N) circle (1pt) node[left] {$N$};\n"
            "\\fill (I) circle (1pt) node[below] {$I$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AB = AC = %s\\text{ cm}$ và $\\widehat{ABC} = \\widehat{ACB} = %s^\\circ$. Tia phân giác của góc $B$ cắt cạnh $AC$ tại $M$, tia phân giác của góc $C$ cắt cạnh $AB$ tại $N$. \\\\*
            a) Tính số đo $\\widehat{BAC}$ và chứng minh rằng $\\Delta ABM = \\Delta ACN$. \\\\*
            b) Gọi $I$ là giao điểm của $BM$ và $CN$. Chứng minh $\\Delta IBM = \\Delta ICN$ và tính độ dài $BN$ biết $AM = %s\\text{ cm}$.
            %s'''
            % (len_AB, ang_B, len_AM, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABC$ có $\\widehat{BAC} = 180^\\circ - (\\widehat{ABC} + \\widehat{ACB}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\*
            Vì $BM$ là tia phân giác của $\\widehat{ABC}$ và $CN$ là tia phân giác của $\\widehat{ACB}$ nên:\\\\*
            $\\widehat{ABM} = \\widehat{MBC} = \\dfrac{\\widehat{ABC}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$;\\\\*
            $\\widehat{ACN} = \\widehat{NCB} = \\dfrac{\\widehat{ACB}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$. Do đó $\\widehat{ABM} = \\widehat{ACN}$.\\\\*
            Xét $\\Delta ABM$ và $\\Delta ACN$ có: $\\widehat{BAM} = \\widehat{CAN}$ (góc chung), $AB = AC = %s\\text{ cm}$, $\\widehat{ABM} = \\widehat{ACN} = %s^\\circ$.\\\\*
            Vậy $\\Delta ABM = \\Delta ACN$ (g.c.g).
            \\item Từ $\\Delta ABM = \\Delta ACN$ suy ra $AN = AM = %s\\text{ cm}$ (hai cạnh tương ứng) và $\\widehat{AMB} = \\widehat{ANC}$ (hai góc tương ứng).\\\\*
            Vì $N$ nằm giữa $A$ và $B$ nên $BN = AB - AN = %s - %s = %s\\text{ cm}$. Tương tự $CM = AC - AM = %s\\text{ cm}$, do đó $BN = CM$.\\\\*
            Ta có $\\widehat{IMB} = 180^\\circ - \\widehat{AMB}$ và $\\widehat{INC} = 180^\\circ - \\widehat{ANC}$ (kề bù), mà $\\widehat{AMB} = \\widehat{ANC}$ nên $\\widehat{IMB} = \\widehat{INC}$.\\\\*
            Xét $\\Delta IBM$ và $\\Delta ICN$ có: $\\widehat{IBM} = \\widehat{ICN} = %s^\\circ$, $BM_{\\text{đoạn}} = CM = BN = %s\\text{ cm}$ (xét cặp cạnh $CM = BN$), $\\widehat{IMB} = \\widehat{INC}$.\\\\*
            Vậy $\\Delta IBM = \\Delta ICN$ (g.c.g).
            \\end{enumEX}'''
            % (ang_B, ang_B, ang_A, ang_B, half_B, ang_B, half_B, len_AB, half_B, len_AM, len_AB, len_AM, len_CM, len_CM, half_B, len_CM)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
