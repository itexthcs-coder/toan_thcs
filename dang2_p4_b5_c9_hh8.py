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


def bt_dang2_p4_b5_c9_hh8(self):
    # Dạng 2: Tìm tâm phối cảnh và tỉ số đồng dạng của hai đoạn thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([2, 3, 4])
        n = random.choice([5, 7])
        ab = 2 * m
        cd = 2 * n
        h = (m + n) * random.choice([1, 2])
        h_cd = h * n // (m + n)
        ti_so = latex(Rational(cd, ab))

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (B) at (2.4,3);\n'
            '\\coordinate (D) at (-1.2,0);\n'
            '\\coordinate (C) at (4.8,0);\n'
            '\\coordinate (O) at (1.6,2);\n'
            '\\coordinate (H) at (1.2,3);\n'
            '\\coordinate (K) at (1.2,0);\n'
            '\\draw[line width=1pt] (A)--(B) (C)--(D) (A)--(C) (B)--(D);\n'
            '\\draw[line width=1pt, dashed] (H)--(K);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (O) circle (1pt) node[right] {$O$};\n'
            '\\fill (H) circle (1pt) node[above] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đoạn thẳng song song $AB$ và $CD$ có độ dài lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$, '
            'khoảng cách giữa hai đường thẳng chứa chúng bằng $%s\\text{ cm}$. Biết hai đường thẳng $AC$ và $BD$ cắt nhau tại $O$ '
            '(với $O$ nằm giữa hai đường thẳng $AB$ và $CD$).\\\n'
            'a) Chứng minh đoạn thẳng $CD$ là hình đồng dạng phối cảnh của đoạn thẳng $AB$ tâm $O$ và tìm tỉ số đồng dạng.\\\n'
            'b) Tính khoảng cách từ điểm $O$ đến đường thẳng $CD$.\n%s'
            % (ab, cd, h, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $AB // CD$ nên hai đường thẳng $AC$ và $BD$ cắt nhau tại $O$ tạo thành hai tam giác đồng dạng $\\Delta OCD \\backsim \\Delta OAB$ (góc - góc).\\\n'
            'Suy ra $\\frac{OC}{OA} = \\frac{OD}{OB} = \\frac{CD}{AB} = \\frac{%s}{%s} = %s$.\\\n'
            'Do các điểm tương ứng $C, D$ lần lượt nằm trên các tia đối của tia $OA, OB$ và thỏa mãn $\\frac{OC}{OA} = \\frac{OD}{OB} = %s$ '
            'nên đoạn thẳng $CD$ là hình đồng dạng phối cảnh của đoạn thẳng $AB$ với tâm phối cảnh là $O$ và tỉ số đồng dạng $k = %s$.\n'
            '\\item Qua $O$ kẻ đường thẳng vuông góc với $AB$ tại $H$ và vuông góc với $CD$ tại $K$. Khi đó $H, O, K$ thẳng hàng và $HK = %s\\text{ cm}$ là khoảng cách giữa hai đường thẳng $AB$ và $CD$.\\\n'
            'Xét hai tam giác vuông $\\Delta OCK$ và $\\Delta OAH$ có $\\widehat{COK} = \\widehat{AOH}$ (hai góc đối đỉnh) nên $\\Delta OCK \\backsim \\Delta OAH$ (góc nhọn).\\\n'
            'Suy ra $\\frac{OK}{OH} = \\frac{OC}{OA} = %s$, hay $\\frac{OK}{%s - OK} = \\frac{%s}{%s}$.\\\n'
            'Giải phương trình trên ta được: $%s \\cdot OK = %s(%s - OK) \\Leftrightarrow %s \\cdot OK = %s \\Leftrightarrow OK = %s\\text{ cm}$.\\\n'
            'Vậy khoảng cách từ điểm $O$ đến đường thẳng $CD$ bằng $%s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (
                cd, ab, ti_so, ti_so, ti_so,
                h, ti_so, h, n, m,
                m, n, h, m + n, n * h, h_cd,
                h_cd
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
