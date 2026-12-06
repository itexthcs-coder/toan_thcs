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

def bt_dang19_p4_b2_c4_hh7(self):
    # Dạng 19: Ứng dụng thực tế - Kĩ thuật mộc dùng compa chia đôi góc bàn gỗ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        r1 = random.choice([10, 12, 15])
        r2 = random.choice([8, 10, 12])
        goc_xoy = random.choice([70, 80, 90, 100])
        goc_xom = goc_xoy // 2

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (5,0);\n'
            '\\coordinate (Y) at (2.5,4.3);\n'
            '\\coordinate (A) at (2.4,0);\n'
            '\\coordinate (B) at (1.2,2.08);\n'
            '\\coordinate (M) at (3.6,2.08);\n'
            '\\draw[line width=1pt] (O)--(X) (O)--(Y) (O)--(M);\n'
            '\\draw[line width=1pt, dashed] (A)--(M) (B)--(M);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\node[below] at (X) {$x$};\n'
            '\\node[above] at (Y) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một người thợ mộc muốn vạch đường cưa chia đôi một góc mặt bàn gỗ $\\widehat{xOy} = %s^\\circ$ nhưng không có thước đo góc, chỉ có một chiếc compa và thước thẳng không chia vạch. Người thợ thực hiện các bước sau:\\*
            - Đặt mũi nhọn compa tại đỉnh $O$, mở khẩu độ $%s\\text{ cm}$ vạch một cung tròn cắt hai mép bàn $Ox, Oy$ lần lượt tại $A$ và $B$.\\*
            - Tiếp theo, mở khẩu độ compa bằng $%s\\text{ cm}$, lần lượt đặt mũi nhọn tại $A$ và $B$ để vạch hai cung tròn cắt nhau tại điểm $M$ nằm bên trong góc $\\widehat{xOy}$ (như hình vẽ).\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $\\Delta OAM = \\Delta OBM$.
            \\item Lập luận để chứng minh đường thẳng nối $O$ với $M$ chia góc bàn $\\widehat{xOy}$ thành hai phần bằng nhau và tính số đo mỗi phần đó.
            \\end{enumEX}'''
            % (goc_xoy, r1, r2, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Theo cách dựng bằng compa của người thợ mộc, ta có:\\*
            - $A$ và $B$ cùng nằm trên cung tròn tâm $O$ bán kính $%s\\text{ cm}$ nên $OA = OB = %s\\text{ cm}$.\\*
            - $M$ là giao điểm của hai cung tròn tâm $A$ và tâm $B$ có cùng bán kính $%s\\text{ cm}$ nên $AM = BM = %s\\text{ cm}$.\\*
            Xét $\\Delta OAM$ và $\\Delta OBM$ có:\\*
            $OA = OB = %s\\text{ cm}$ (chứng minh trên);\\*
            $AM = BM = %s\\text{ cm}$ (chứng minh trên);\\*
            $OM$ là cạnh chung.\\*
            Vậy $\\Delta OAM = \\Delta OBM$ (c.c.c).
            \\item Từ $\\Delta OAM = \\Delta OBM$ (chứng minh ở câu a) suy ra hai góc tương ứng bằng nhau: $\\widehat{AOM} = \\widehat{BOM}$.\\*
            Vì điểm $M$ nằm bên trong góc $\\widehat{xOy}$ nên tia $OM$ nằm giữa hai tia $Ox$ và $Oy$.\\*
            Do đó tia $OM$ là tia phân giác của góc $\\widehat{xOy}$, chia góc bàn thành hai phần bằng nhau.\\*
            Số đo mỗi phần góc là: $\\widehat{xOM} = \\widehat{yOM} = \\dfrac{\\widehat{xOy}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.
            \\end{enumEX}'''
            % (r1, r1, r2, r2, r1, r2, goc_xoy, goc_xom)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
