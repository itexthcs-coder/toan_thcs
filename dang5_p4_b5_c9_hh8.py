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


def bt_dang5_p4_b5_c9_hh8(self):
    # Dạng 5: Hệ thức đường cao và trung điểm trong tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_val = random.choice([1, 2])
        ab = 3 * k_val
        ac = 4 * k_val
        bc = 5 * k_val
        tich_str = latex(Rational(144 * k_val * k_val, 25))

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.8,2.4);\n'
            '\\coordinate (H) at (1.8,0);\n'
            '\\coordinate (M) at ($(B)!0.5!(C)$);\n'
            '\\coordinate (I) at (1.152,1.536);\n'
            '\\coordinate (K) at (2.952,1.536);\n'
            '\\coordinate (O) at (intersection of A--H and I--K);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(H) (H)--(I) (H)--(K) (I)--(K);\n'
            '\\draw[line width=1pt, dashed] (A)--(M);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (I) circle (1pt) node[above left] {$I$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, đường cao $AH$. '
            'Gọi $I$ và $K$ lần lượt là hình chiếu vuông góc của $H$ trên $AB$ và $AC$.\\\n'
            'a) Chứng minh rằng $AI \\cdot AB = AK \\cdot AC$ và tính giá trị tích đó.\\\n'
            'b) Gọi $O$ là giao điểm của $AH$ và $IK$, $M$ là trung điểm của $BC$. Chứng minh $AM \\perp IK$.\n%s'
            % (ab, ac, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta AIH$ (vuông tại $I$) và $\\Delta AHB$ (vuông tại $H$) có góc $\\widehat{BAH}$ chung nên $\\Delta AIH \\backsim \\Delta AHB$ (góc nhọn).\\\n'
            'Suy ra $\\frac{AI}{AH} = \\frac{AH}{AB} \\Rightarrow AI \\cdot AB = AH^2$ (1).\\\n'
            'Tương tự, $\\Delta AKH \\backsim \\Delta AHC$ (góc nhọn) nên $\\frac{AK}{AH} = \\frac{AH}{AC} \\Rightarrow AK \\cdot AC = AH^2$ (2).\\\n'
            'Từ (1) và (2) suy ra $AI \\cdot AB = AK \\cdot AC = AH^2$.\\\n'
            'Áp dụng định lí Pythagore cho $\\Delta ABC$ vuông tại $A$, ta có $BC = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\\n'
            'Mặt khác $\\Delta AHB \\backsim \\Delta CAB$ nên $AH = \\frac{AB \\cdot AC}{BC} = \\frac{%s \\cdot %s}{%s}$.\\\n'
            'Vậy $AI \\cdot AB = AK \\cdot AC = AH^2 = %s\\text{ cm}^2$.\n'
            '\\item Tứ giác $AIHK$ có ba góc vuông $\\widehat{A} = \\widehat{I} = \\widehat{K} = 90^\\circ$ nên $AIHK$ là hình chữ nhật.\\\n'
            'Do đó hai đường chéo $AH$ và $IK$ cắt nhau tại trung điểm $O$ của mỗi đường, suy ra $OA = OK$, nên $\\Delta OAK$ cân tại $O$, tức là $\\widehat{OAK} = \\widehat{OKA}$ (hay $\\widehat{HAC} = \\widehat{IKA}$).\\\n'
            'Vì $AM$ là đường trung tuyến ứng với cạnh huyền $BC$ của tam giác vuông $ABC$ nên $MA = MC = \\frac{1}{2}BC$, suy ra $\\Delta MAC$ cân tại $M$, do đó $\\widehat{MAC} = \\widehat{MCA}$.\\\n'
            'Gọi $E$ là giao điểm của $AM$ và $IK$. Trong $\\Delta AKE$, ta có: $\\widehat{EAK} + \\widehat{EKA} = \\widehat{MCA} + \\widehat{HAC} = 90^\\circ$ (vì $\\Delta AHC$ vuông tại $H$).\\\n'
            'Suy ra $\\widehat{AEK} = 90^\\circ$, hay $AM \\perp IK$.\n'
            '\\end{enumEX}'
            % (ab, ac, bc, ab, ac, bc, tich_str)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
